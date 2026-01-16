"""Flight Service API - Search and book flights for travel planning."""

from fastapi import FastAPI, HTTPException, Query, Path, Body
from pydantic import BaseModel, Field
from typing import Optional, Literal
from datetime import datetime
from enum import Enum
import uuid

from data import FLIGHTS, AIRLINES, AIRPORTS, bookings, get_future_date

app = FastAPI(
    title="Flight Service API",
    description="""
## Flight Search and Booking Service

This service enables searching and booking flights between major airports worldwide.

### Key Features
- **Search Flights**: Find available flights between airports with pricing for economy and business class
- **Book Flights**: Reserve seats and receive instant confirmation
- **View Bookings**: Retrieve booking details using booking ID

### Supported Airports
| Code | City | Airport Name |
|------|------|--------------|
| JFK | New York | John F. Kennedy International |
| LAX | Los Angeles | Los Angeles International |
| CDG | Paris | Charles de Gaulle |
| LHR | London | Heathrow |
| NRT | Tokyo | Narita International |
| FCO | Rome | Leonardo da Vinci |
| BCN | Barcelona | Barcelona-El Prat |

### Available Routes
- **From New York (JFK)**: Paris, London, Tokyo
- **From Los Angeles (LAX)**: Paris
- **From Paris (CDG)**: New York, Rome
- **From London (LHR)**: New York, Barcelona

### Airlines
Air France (AF), American Airlines (AA), Delta (DL), British Airways (BA), United (UA), Lufthansa (LH)
    """,
    version="1.0.0",
    contact={"name": "Travel API Support", "email": "api@travel-demo.com"},
)


class CabinClass(str, Enum):
    economy = "economy"
    business = "business"


class FlightSearchResult(BaseModel):
    """Flight search result with pricing and availability."""

    id: str = Field(..., description="Unique flight identifier (e.g., FL001)", examples=["FL001", "FL002"])
    airline: str = Field(..., description="Airline code", examples=["AF", "BA", "AA"])
    airline_name: str = Field(..., description="Full airline name", examples=["Air France", "British Airways"])
    flight_number: str = Field(..., description="Flight number", examples=["AF001", "BA178"])
    origin: str = Field(..., description="Origin airport code", examples=["JFK", "LAX"])
    origin_city: str = Field(..., description="Origin city name", examples=["New York", "Los Angeles"])
    destination: str = Field(..., description="Destination airport code", examples=["CDG", "LHR"])
    destination_city: str = Field(..., description="Destination city name", examples=["Paris", "London"])
    departure_time: str = Field(..., description="Departure time (local)", examples=["08:00", "17:30"])
    arrival_time: str = Field(..., description="Arrival time (local)", examples=["21:30", "07:00"])
    duration_hours: float = Field(..., description="Flight duration in hours", examples=[7.5, 8.0])
    date: str = Field(..., description="Flight date", examples=["2025-03-15"])
    price_economy: int = Field(..., description="Total economy price for all passengers (USD)", examples=[1040, 1300])
    price_business: int = Field(..., description="Total business class price for all passengers (USD)", examples=[3900, 4800])
    available_seats: int = Field(..., description="Number of available seats", examples=[45, 23])

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "id": "FL001",
                    "airline": "AF",
                    "airline_name": "Air France",
                    "flight_number": "AF001",
                    "origin": "JFK",
                    "origin_city": "New York",
                    "destination": "CDG",
                    "destination_city": "Paris",
                    "departure_time": "08:00",
                    "arrival_time": "21:30",
                    "duration_hours": 7.5,
                    "date": "2025-03-15",
                    "price_economy": 1300,
                    "price_business": 4800,
                    "available_seats": 45,
                }
            ]
        }
    }


class BookingRequest(BaseModel):
    """Request to book a flight."""

    flight_id: str = Field(
        ...,
        description="Flight ID from search results (e.g., FL001, FL002)",
        examples=["FL001", "FL003"],
    )
    date: str = Field(
        ...,
        description="Travel date in YYYY-MM-DD format",
        examples=["2025-03-15", "2025-04-20"],
    )
    passengers: int = Field(
        ...,
        ge=1,
        le=9,
        description="Number of passengers (1-9)",
        examples=[1, 2, 4],
    )
    cabin_class: Literal["economy", "business"] = Field(
        default="economy",
        description="Cabin class: 'economy' for standard seating, 'business' for premium service",
        examples=["economy", "business"],
    )
    passenger_name: str = Field(
        ...,
        description="Full name of the primary passenger",
        examples=["John Doe", "Jane Smith"],
    )
    email: str = Field(
        ...,
        description="Email address for booking confirmation",
        examples=["john.doe@example.com"],
    )

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "flight_id": "FL001",
                    "date": "2025-03-15",
                    "passengers": 2,
                    "cabin_class": "economy",
                    "passenger_name": "John Doe",
                    "email": "john.doe@example.com",
                }
            ]
        }
    }


class BookingResponse(BaseModel):
    """Confirmed flight booking details."""

    booking_id: str = Field(..., description="Unique booking reference", examples=["BK-A1B2C3D4"])
    status: str = Field(..., description="Booking status", examples=["confirmed"])
    flight_id: str = Field(..., description="Booked flight ID", examples=["FL001"])
    flight_number: str = Field(..., description="Flight number", examples=["AF001"])
    origin: str = Field(..., description="Departure airport code", examples=["JFK"])
    destination: str = Field(..., description="Arrival airport code", examples=["CDG"])
    date: str = Field(..., description="Travel date", examples=["2025-03-15"])
    passengers: int = Field(..., description="Number of passengers", examples=[2])
    cabin_class: str = Field(..., description="Cabin class booked", examples=["economy"])
    total_price: float = Field(..., description="Total price for all passengers (USD)", examples=[1300.0])
    passenger_name: str = Field(..., description="Primary passenger name", examples=["John Doe"])
    email: str = Field(..., description="Contact email", examples=["john.doe@example.com"])
    confirmation_code: str = Field(..., description="Confirmation code for check-in", examples=["CONF-X1Y2Z3"])

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "booking_id": "BK-A1B2C3D4",
                    "status": "confirmed",
                    "flight_id": "FL001",
                    "flight_number": "AF001",
                    "origin": "JFK",
                    "destination": "CDG",
                    "date": "2025-03-15",
                    "passengers": 2,
                    "cabin_class": "economy",
                    "total_price": 1300.0,
                    "passenger_name": "John Doe",
                    "email": "john.doe@example.com",
                    "confirmation_code": "CONF-X1Y2Z3",
                }
            ]
        }
    }


@app.get("/", tags=["Info"])
def root():
    """Get service information and available endpoints."""
    return {
        "service": "Flight Service",
        "version": "1.0.0",
        "description": "Search and book flights between major airports",
        "endpoints": [
            {"path": "/flights/search", "method": "GET", "description": "Search for flights"},
            {"path": "/flights/{flight_id}", "method": "GET", "description": "Get flight details"},
            {"path": "/flights/book", "method": "POST", "description": "Book a flight"},
            {"path": "/bookings/{booking_id}", "method": "GET", "description": "Get booking details"},
            {"path": "/airports", "method": "GET", "description": "List all airports"},
        ],
    }


@app.get(
    "/flights/search",
    response_model=list[FlightSearchResult],
    tags=["Flights"],
    summary="Search for available flights",
    response_description="List of available flights sorted by economy price (lowest first)",
)
def search_flights(
    origin: str = Query(
        ...,
        description="Origin airport code. Supported: JFK (New York), LAX (Los Angeles), CDG (Paris), LHR (London), NRT (Tokyo), FCO (Rome), BCN (Barcelona)",
        examples=["JFK", "LAX", "LHR"],
    ),
    destination: str = Query(
        ...,
        description="Destination airport code. Same codes as origin.",
        examples=["CDG", "LHR", "NRT"],
    ),
    date: str = Query(
        ...,
        description="Travel date in YYYY-MM-DD format",
        examples=["2025-03-15", "2025-04-20"],
    ),
    passengers: int = Query(
        1,
        ge=1,
        le=9,
        description="Number of passengers (1-9). Prices in results are total for all passengers.",
        examples=[1, 2, 4],
    ),
):
    """
    Search for available flights between two airports.

    **How to use:**
    1. Specify origin and destination airport codes (e.g., JFK, CDG)
    2. Provide the travel date in YYYY-MM-DD format
    3. Specify number of passengers

    **Returns:**
    - List of available flights with economy and business class pricing
    - Prices shown are TOTAL for all passengers
    - Results sorted by economy price (cheapest first)

    **Example:**
    Search flights from New York to Paris for 2 passengers:
    ```
    GET /flights/search?origin=JFK&destination=CDG&date=2025-03-15&passengers=2
    ```

    **Common Routes:**
    - JFK → CDG (New York to Paris): ~7.5 hours, $520-$650/person
    - JFK → LHR (New York to London): ~7 hours, $480-$550/person
    - JFK → NRT (New York to Tokyo): ~14 hours, $1200/person
    """
    origin = origin.upper()
    destination = destination.upper()

    if origin not in AIRPORTS:
        raise HTTPException(
            status_code=400,
            detail=f"Unknown origin airport: {origin}. Supported airports: {', '.join(AIRPORTS.keys())}",
        )
    if destination not in AIRPORTS:
        raise HTTPException(
            status_code=400,
            detail=f"Unknown destination airport: {destination}. Supported airports: {', '.join(AIRPORTS.keys())}",
        )

    results = []
    for flight in FLIGHTS:
        if flight["origin"] == origin and flight["destination"] == destination:
            if flight["available_seats"] >= passengers:
                airline_info = next((a for a in AIRLINES if a["code"] == flight["airline"]), None)
                results.append(
                    FlightSearchResult(
                        id=flight["id"],
                        airline=flight["airline"],
                        airline_name=airline_info["name"] if airline_info else flight["airline"],
                        flight_number=flight["flight_number"],
                        origin=flight["origin"],
                        origin_city=AIRPORTS[flight["origin"]]["city"],
                        destination=flight["destination"],
                        destination_city=AIRPORTS[flight["destination"]]["city"],
                        departure_time=flight["departure_time"],
                        arrival_time=flight["arrival_time"],
                        duration_hours=flight["duration_hours"],
                        date=date,
                        price_economy=flight["price_economy"] * passengers,
                        price_business=flight["price_business"] * passengers,
                        available_seats=flight["available_seats"],
                    )
                )

    return sorted(results, key=lambda x: x.price_economy)


@app.get(
    "/flights/{flight_id}",
    tags=["Flights"],
    summary="Get flight details",
    response_description="Detailed flight information including airport details",
)
def get_flight(
    flight_id: str = Path(
        ...,
        description="Flight ID from search results (e.g., FL001)",
        examples=["FL001", "FL002", "FL003"],
    ),
):
    """
    Get detailed information about a specific flight.

    **Use this to:**
    - View complete flight details before booking
    - Check current seat availability
    - Get full airport information

    **Example:**
    ```
    GET /flights/FL001
    ```
    """
    flight = next((f for f in FLIGHTS if f["id"] == flight_id), None)
    if not flight:
        raise HTTPException(status_code=404, detail=f"Flight not found: {flight_id}")

    airline_info = next((a for a in AIRLINES if a["code"] == flight["airline"]), None)

    return {
        **flight,
        "airline_name": airline_info["name"] if airline_info else flight["airline"],
        "origin_airport": AIRPORTS.get(flight["origin"]),
        "destination_airport": AIRPORTS.get(flight["destination"]),
    }


@app.post(
    "/flights/book",
    response_model=BookingResponse,
    tags=["Bookings"],
    summary="Book a flight",
    response_description="Confirmed booking with confirmation code",
)
def book_flight(
    booking: BookingRequest = Body(
        ...,
        examples=[
            {
                "flight_id": "FL001",
                "date": "2025-03-15",
                "passengers": 2,
                "cabin_class": "economy",
                "passenger_name": "John Doe",
                "email": "john.doe@example.com",
            }
        ],
    ),
):
    """
    Book a flight for the specified passengers.

    **Required information:**
    - `flight_id`: Get this from /flights/search results
    - `date`: Travel date (must match search date)
    - `passengers`: Number of travelers
    - `cabin_class`: "economy" or "business"
    - `passenger_name`: Primary passenger's full name
    - `email`: For booking confirmation

    **Returns:**
    - `booking_id`: Your booking reference (e.g., BK-A1B2C3D4)
    - `confirmation_code`: Use this for check-in (e.g., CONF-X1Y2Z3)
    - `total_price`: Final price for all passengers

    **Example Request:**
    ```json
    {
        "flight_id": "FL001",
        "date": "2025-03-15",
        "passengers": 2,
        "cabin_class": "economy",
        "passenger_name": "John Doe",
        "email": "john.doe@example.com"
    }
    ```

    **Pricing:**
    - Economy: $480-$1200 per person depending on route
    - Business: $1900-$5500 per person depending on route
    """
    flight = next((f for f in FLIGHTS if f["id"] == booking.flight_id), None)
    if not flight:
        raise HTTPException(status_code=404, detail=f"Flight not found: {booking.flight_id}")

    if flight["available_seats"] < booking.passengers:
        raise HTTPException(
            status_code=400,
            detail=f"Not enough seats available. Requested: {booking.passengers}, Available: {flight['available_seats']}",
        )

    if booking.cabin_class not in ["economy", "business"]:
        raise HTTPException(status_code=400, detail="Invalid cabin class. Use 'economy' or 'business'")

    price_per_person = flight["price_economy"] if booking.cabin_class == "economy" else flight["price_business"]
    total_price = price_per_person * booking.passengers

    booking_id = f"BK-{uuid.uuid4().hex[:8].upper()}"
    confirmation_code = f"CONF-{uuid.uuid4().hex[:6].upper()}"

    booking_record = {
        "booking_id": booking_id,
        "status": "confirmed",
        "flight_id": booking.flight_id,
        "flight_number": flight["flight_number"],
        "origin": flight["origin"],
        "destination": flight["destination"],
        "date": booking.date,
        "passengers": booking.passengers,
        "cabin_class": booking.cabin_class,
        "total_price": total_price,
        "passenger_name": booking.passenger_name,
        "email": booking.email,
        "confirmation_code": confirmation_code,
        "created_at": datetime.now().isoformat(),
    }

    bookings[booking_id] = booking_record

    # Update available seats
    flight["available_seats"] -= booking.passengers

    return BookingResponse(**booking_record)


@app.get(
    "/bookings/{booking_id}",
    tags=["Bookings"],
    summary="Get booking details",
    response_description="Complete booking information",
)
def get_booking(
    booking_id: str = Path(
        ...,
        description="Booking ID received when booking was created (e.g., BK-A1B2C3D4)",
        examples=["BK-A1B2C3D4"],
    ),
):
    """
    Retrieve details of an existing flight booking.

    **Use this to:**
    - View booking confirmation details
    - Get the confirmation code for check-in
    - Verify booking status

    **Example:**
    ```
    GET /bookings/BK-A1B2C3D4
    ```
    """
    if booking_id not in bookings:
        raise HTTPException(status_code=404, detail=f"Booking not found: {booking_id}")
    return bookings[booking_id]


@app.get(
    "/airports",
    tags=["Info"],
    summary="List all airports",
    response_description="Dictionary of all supported airports",
)
def list_airports():
    """
    List all available airports in the system.

    **Returns airport information including:**
    - Airport code (IATA)
    - City name
    - Full airport name

    **Supported airports:**
    - JFK: New York - John F. Kennedy International
    - LAX: Los Angeles - Los Angeles International
    - CDG: Paris - Charles de Gaulle
    - LHR: London - Heathrow
    - NRT: Tokyo - Narita International
    - FCO: Rome - Leonardo da Vinci
    - BCN: Barcelona - Barcelona-El Prat
    """
    return AIRPORTS


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8001)
