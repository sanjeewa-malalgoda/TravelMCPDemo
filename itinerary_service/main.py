"""
Itinerary Service API - Create and manage complete travel itineraries.

This service orchestrates flights, hotels, and activities into cohesive trip plans.
It's the key service for AI agents to create end-to-end travel experiences.
"""

from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel
from typing import Optional
from datetime import datetime
import uuid
import httpx

from data import itineraries, ITINERARY_TEMPLATES

app = FastAPI(
    title="Itinerary Service API",
    description="Create and manage complete travel itineraries combining flights, hotels, and activities",
    version="1.0.0",
)

# Service URLs (configurable for different environments)
FLIGHT_SERVICE_URL = "http://localhost:8001"
HOTEL_SERVICE_URL = "http://localhost:8002"
ACTIVITY_SERVICE_URL = "http://localhost:8003"


class FlightBooking(BaseModel):
    flight_id: str
    date: str
    passengers: int
    cabin_class: str = "economy"


class HotelBooking(BaseModel):
    hotel_id: str
    room_type: str
    check_in: str
    check_out: str
    guests: int


class ActivityBooking(BaseModel):
    activity_id: str
    date: str
    time: str
    participants: int


class ItineraryRequest(BaseModel):
    """Request to create a complete itinerary."""
    traveler_name: str
    email: str
    outbound_flight: FlightBooking
    return_flight: Optional[FlightBooking] = None
    hotel: HotelBooking
    activities: list[ActivityBooking] = []


class TripSearchRequest(BaseModel):
    """Request for AI-powered trip search."""
    origin: str
    destination: str
    departure_date: str
    return_date: str
    travelers: int
    budget: Optional[float] = None
    trip_style: Optional[str] = None  # romantic, adventure, cultural, foodie, budget


class ItineraryItem(BaseModel):
    type: str  # flight, hotel, activity
    booking_id: str
    confirmation_code: str
    details: dict
    price: float


class ItineraryResponse(BaseModel):
    itinerary_id: str
    status: str
    traveler_name: str
    email: str
    items: list[ItineraryItem]
    total_price: float
    created_at: str


@app.get("/")
def root():
    return {
        "service": "Itinerary Service",
        "version": "1.0.0",
        "description": "Orchestrates complete travel itineraries",
        "endpoints": [
            "/itineraries/create",
            "/itineraries/{itinerary_id}",
            "/itineraries/search-trip",
            "/templates",
        ],
    }


@app.get("/templates")
def get_templates():
    """Get available itinerary templates/trip styles."""
    return {
        "templates": ITINERARY_TEMPLATES,
        "usage": "Use trip_style parameter in /itineraries/search-trip to filter recommendations",
    }


@app.post("/itineraries/search-trip")
async def search_trip(request: TripSearchRequest):
    """
    Search for a complete trip package.

    This endpoint queries all services to find:
    - Available flights (outbound and return)
    - Hotels at the destination
    - Activities matching the trip style

    Returns curated options within budget if specified.
    """
    results = {
        "search_criteria": {
            "origin": request.origin,
            "destination": request.destination,
            "departure_date": request.departure_date,
            "return_date": request.return_date,
            "travelers": request.travelers,
            "budget": request.budget,
            "trip_style": request.trip_style,
        },
        "flights": {"outbound": [], "return": []},
        "hotels": [],
        "activities": [],
        "recommended_packages": [],
    }

    # Get trip style preferences
    style = ITINERARY_TEMPLATES.get(request.trip_style, {})
    min_stars = style.get("hotel_min_stars", 1)
    preferred_categories = style.get("recommended_activities", [])

    async with httpx.AsyncClient(timeout=10.0) as client:
        # Search outbound flights
        try:
            response = await client.get(
                f"{FLIGHT_SERVICE_URL}/flights/search",
                params={
                    "origin": request.origin,
                    "destination": request.destination,
                    "date": request.departure_date,
                    "passengers": request.travelers,
                },
            )
            if response.status_code == 200:
                results["flights"]["outbound"] = response.json()
        except Exception as e:
            results["flights"]["outbound_error"] = str(e)

        # Search return flights
        try:
            response = await client.get(
                f"{FLIGHT_SERVICE_URL}/flights/search",
                params={
                    "origin": request.destination,
                    "destination": request.origin,
                    "date": request.return_date,
                    "passengers": request.travelers,
                },
            )
            if response.status_code == 200:
                results["flights"]["return"] = response.json()
        except Exception as e:
            results["flights"]["return_error"] = str(e)

        # Search hotels
        try:
            # Map airport codes to city names for hotel search
            city_map = {
                "CDG": "Paris", "JFK": "New York", "LHR": "London",
                "NRT": "Tokyo", "FCO": "Rome", "BCN": "Barcelona",
            }
            city = city_map.get(request.destination, request.destination)

            response = await client.get(
                f"{HOTEL_SERVICE_URL}/hotels/search",
                params={
                    "city": city,
                    "check_in": request.departure_date,
                    "check_out": request.return_date,
                    "guests": request.travelers,
                    "min_stars": min_stars,
                },
            )
            if response.status_code == 200:
                results["hotels"] = response.json()
        except Exception as e:
            results["hotels_error"] = str(e)

        # Search activities
        try:
            city = city_map.get(request.destination, request.destination)

            # Search for each preferred category
            all_activities = []
            categories_to_search = preferred_categories if preferred_categories else ["Art", "Food", "Culture", "Adventure"]

            for category in categories_to_search:
                try:
                    response = await client.get(
                        f"{ACTIVITY_SERVICE_URL}/activities/search",
                        params={
                            "city": city,
                            "date": request.departure_date,
                            "category": category,
                            "participants": request.travelers,
                        },
                    )
                    if response.status_code == 200:
                        all_activities.extend(response.json())
                except:
                    pass

            # Remove duplicates by activity ID
            seen = set()
            unique_activities = []
            for act in all_activities:
                if act["id"] not in seen:
                    seen.add(act["id"])
                    unique_activities.append(act)

            results["activities"] = unique_activities
        except Exception as e:
            results["activities_error"] = str(e)

    # Generate recommended packages if we have results
    if results["flights"]["outbound"] and results["hotels"]:
        packages = _generate_packages(results, request.budget, request.travelers)
        results["recommended_packages"] = packages

    return results


def _generate_packages(results: dict, budget: Optional[float], travelers: int) -> list:
    """Generate recommended trip packages from search results."""
    packages = []

    outbound_flights = results["flights"]["outbound"][:3]  # Top 3
    return_flights = results["flights"]["return"][:3]
    hotels = results["hotels"][:3]
    activities = results["activities"][:3]

    # Create budget package
    if outbound_flights and hotels:
        cheapest_outbound = min(outbound_flights, key=lambda x: x["price_economy"])
        cheapest_return = min(return_flights, key=lambda x: x["price_economy"]) if return_flights else None
        cheapest_hotel = min(hotels, key=lambda x: x["rooms"][0]["total_price"] if x["rooms"] else float("inf"))

        flight_cost = cheapest_outbound["price_economy"]
        if cheapest_return:
            flight_cost += cheapest_return["price_economy"]

        hotel_cost = cheapest_hotel["rooms"][0]["total_price"] if cheapest_hotel["rooms"] else 0

        total = flight_cost + hotel_cost

        package = {
            "name": "Budget Friendly",
            "total_price": total,
            "breakdown": {
                "flights": flight_cost,
                "hotel": hotel_cost,
                "activities": 0,
            },
            "outbound_flight": {
                "id": cheapest_outbound["id"],
                "flight_number": cheapest_outbound["flight_number"],
                "price": cheapest_outbound["price_economy"],
            },
            "return_flight": {
                "id": cheapest_return["id"],
                "flight_number": cheapest_return["flight_number"],
                "price": cheapest_return["price_economy"],
            } if cheapest_return else None,
            "hotel": {
                "id": cheapest_hotel["id"],
                "name": cheapest_hotel["name"],
                "room_type": cheapest_hotel["rooms"][0]["type"],
                "total_price": hotel_cost,
            },
            "activities": [],
        }

        # Add activities if budget allows
        if activities and (budget is None or total + activities[0].get("total_price_for_group", 0) <= budget):
            act = activities[0]
            act_cost = act.get("total_price_for_group", act["price_per_person"] * travelers)
            package["activities"].append({
                "id": act["id"],
                "name": act["name"],
                "price": act_cost,
            })
            package["total_price"] += act_cost
            package["breakdown"]["activities"] = act_cost

        if budget is None or package["total_price"] <= budget:
            packages.append(package)

    # Create premium package
    if outbound_flights and hotels:
        best_outbound = max(outbound_flights, key=lambda x: x.get("available_seats", 0))
        best_return = return_flights[0] if return_flights else None
        best_hotel = max(hotels, key=lambda x: x["rating"])

        # Use business class if available
        flight_cost = best_outbound.get("price_business", best_outbound["price_economy"])
        if best_return:
            flight_cost += best_return.get("price_business", best_return["price_economy"])

        # Use best room
        best_room = max(best_hotel["rooms"], key=lambda x: x["price_per_night"]) if best_hotel["rooms"] else None
        hotel_cost = best_room["total_price"] if best_room else 0

        total = flight_cost + hotel_cost

        package = {
            "name": "Premium Experience",
            "total_price": total,
            "breakdown": {
                "flights": flight_cost,
                "hotel": hotel_cost,
                "activities": 0,
            },
            "outbound_flight": {
                "id": best_outbound["id"],
                "flight_number": best_outbound["flight_number"],
                "price": best_outbound.get("price_business", best_outbound["price_economy"]),
                "cabin": "business",
            },
            "return_flight": {
                "id": best_return["id"],
                "flight_number": best_return["flight_number"],
                "price": best_return.get("price_business", best_return["price_economy"]),
                "cabin": "business",
            } if best_return else None,
            "hotel": {
                "id": best_hotel["id"],
                "name": best_hotel["name"],
                "room_type": best_room["type"] if best_room else "N/A",
                "total_price": hotel_cost,
            },
            "activities": [],
        }

        # Add top activities
        activity_cost = 0
        for act in activities[:2]:
            act_price = act.get("total_price_for_group", act["price_per_person"] * travelers)
            package["activities"].append({
                "id": act["id"],
                "name": act["name"],
                "price": act_price,
            })
            activity_cost += act_price

        package["total_price"] += activity_cost
        package["breakdown"]["activities"] = activity_cost

        if budget is None or package["total_price"] <= budget:
            packages.append(package)

    return packages


@app.post("/itineraries/create", response_model=ItineraryResponse)
async def create_itinerary(request: ItineraryRequest):
    """
    Create a complete itinerary by booking all components.

    This endpoint:
    1. Books the outbound flight
    2. Books the return flight (if provided)
    3. Books the hotel
    4. Books all activities
    5. Creates a unified itinerary with all confirmations
    """
    items = []
    total_price = 0.0
    errors = []

    async with httpx.AsyncClient(timeout=10.0) as client:
        # Book outbound flight
        try:
            response = await client.post(
                f"{FLIGHT_SERVICE_URL}/flights/book",
                json={
                    "flight_id": request.outbound_flight.flight_id,
                    "date": request.outbound_flight.date,
                    "passengers": request.outbound_flight.passengers,
                    "cabin_class": request.outbound_flight.cabin_class,
                    "passenger_name": request.traveler_name,
                    "email": request.email,
                },
            )
            if response.status_code == 200:
                data = response.json()
                items.append(ItineraryItem(
                    type="flight_outbound",
                    booking_id=data["booking_id"],
                    confirmation_code=data["confirmation_code"],
                    details={
                        "flight_number": data["flight_number"],
                        "origin": data["origin"],
                        "destination": data["destination"],
                        "date": data["date"],
                        "cabin_class": data["cabin_class"],
                    },
                    price=data["total_price"],
                ))
                total_price += data["total_price"]
            else:
                errors.append(f"Outbound flight booking failed: {response.text}")
        except Exception as e:
            errors.append(f"Outbound flight booking error: {str(e)}")

        # Book return flight if provided
        if request.return_flight:
            try:
                response = await client.post(
                    f"{FLIGHT_SERVICE_URL}/flights/book",
                    json={
                        "flight_id": request.return_flight.flight_id,
                        "date": request.return_flight.date,
                        "passengers": request.return_flight.passengers,
                        "cabin_class": request.return_flight.cabin_class,
                        "passenger_name": request.traveler_name,
                        "email": request.email,
                    },
                )
                if response.status_code == 200:
                    data = response.json()
                    items.append(ItineraryItem(
                        type="flight_return",
                        booking_id=data["booking_id"],
                        confirmation_code=data["confirmation_code"],
                        details={
                            "flight_number": data["flight_number"],
                            "origin": data["origin"],
                            "destination": data["destination"],
                            "date": data["date"],
                            "cabin_class": data["cabin_class"],
                        },
                        price=data["total_price"],
                    ))
                    total_price += data["total_price"]
                else:
                    errors.append(f"Return flight booking failed: {response.text}")
            except Exception as e:
                errors.append(f"Return flight booking error: {str(e)}")

        # Book hotel
        try:
            response = await client.post(
                f"{HOTEL_SERVICE_URL}/hotels/book",
                json={
                    "hotel_id": request.hotel.hotel_id,
                    "room_type": request.hotel.room_type,
                    "check_in": request.hotel.check_in,
                    "check_out": request.hotel.check_out,
                    "guests": request.hotel.guests,
                    "guest_name": request.traveler_name,
                    "email": request.email,
                },
            )
            if response.status_code == 200:
                data = response.json()
                items.append(ItineraryItem(
                    type="hotel",
                    booking_id=data["booking_id"],
                    confirmation_code=data["confirmation_code"],
                    details={
                        "hotel_name": data["hotel_name"],
                        "room_type": data["room_type"],
                        "check_in": data["check_in"],
                        "check_out": data["check_out"],
                        "nights": data["nights"],
                    },
                    price=data["total_price"],
                ))
                total_price += data["total_price"]
            else:
                errors.append(f"Hotel booking failed: {response.text}")
        except Exception as e:
            errors.append(f"Hotel booking error: {str(e)}")

        # Book activities
        for activity in request.activities:
            try:
                response = await client.post(
                    f"{ACTIVITY_SERVICE_URL}/activities/book",
                    json={
                        "activity_id": activity.activity_id,
                        "date": activity.date,
                        "time": activity.time,
                        "participants": activity.participants,
                        "participant_name": request.traveler_name,
                        "email": request.email,
                    },
                )
                if response.status_code == 200:
                    data = response.json()
                    items.append(ItineraryItem(
                        type="activity",
                        booking_id=data["booking_id"],
                        confirmation_code=data["confirmation_code"],
                        details={
                            "activity_name": data["activity_name"],
                            "date": data["date"],
                            "time": data["time"],
                            "meeting_point": data["meeting_point"],
                        },
                        price=data["total_price"],
                    ))
                    total_price += data["total_price"]
                else:
                    errors.append(f"Activity booking failed: {response.text}")
            except Exception as e:
                errors.append(f"Activity booking error: {str(e)}")

    if not items:
        raise HTTPException(status_code=400, detail=f"No bookings succeeded. Errors: {errors}")

    # Create itinerary
    itinerary_id = f"ITN-{uuid.uuid4().hex[:8].upper()}"

    itinerary = ItineraryResponse(
        itinerary_id=itinerary_id,
        status="confirmed" if not errors else "partial",
        traveler_name=request.traveler_name,
        email=request.email,
        items=items,
        total_price=total_price,
        created_at=datetime.now().isoformat(),
    )

    # Store itinerary
    itineraries[itinerary_id] = {
        **itinerary.model_dump(),
        "errors": errors,
    }

    return itinerary


@app.get("/itineraries/{itinerary_id}")
def get_itinerary(itinerary_id: str):
    """Retrieve a complete itinerary with all booking details."""
    if itinerary_id not in itineraries:
        raise HTTPException(status_code=404, detail="Itinerary not found")
    return itineraries[itinerary_id]


@app.get("/itineraries")
def list_itineraries(email: Optional[str] = None):
    """List all itineraries, optionally filtered by email."""
    if email:
        return [itn for itn in itineraries.values() if itn["email"] == email]
    return list(itineraries.values())


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8004)
