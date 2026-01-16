"""Hotel Service API - Search and book hotels for travel planning."""

from fastapi import FastAPI, HTTPException, Query, Path, Body
from pydantic import BaseModel, Field
from typing import Optional, Literal
from datetime import datetime, timedelta
import uuid

from data import HOTELS, bookings

app = FastAPI(
    title="Hotel Service API",
    description="""
## Hotel Search and Booking Service

Search and book hotels worldwide with room availability and pricing.

### Key Features
- **Search Hotels**: Find available hotels by city, dates, and guest count
- **Filter Options**: Filter by star rating and maximum price
- **Book Rooms**: Reserve rooms and receive instant confirmation
- **View Bookings**: Retrieve booking details using booking ID

### Supported Cities
| City | Hotels Available | Price Range |
|------|------------------|-------------|
| Paris | 3 hotels | $65 - $1,500/night |
| London | 2 hotels | $195 - $480/night |
| Tokyo | 1 hotel | $120 - $200/night |
| Rome | 1 hotel | $165 - $380/night |
| Barcelona | 1 hotel | $140 - $320/night |

### Star Ratings
- ⭐⭐ Budget (2-star): Basic amenities, $65-$90/night
- ⭐⭐⭐⭐ Upscale (4-star): Full amenities, $120-$480/night
- ⭐⭐⭐⭐⭐ Luxury (5-star): Premium service, $350-$1,500/night

### Room Types
Hotels offer various room types: Standard, Deluxe, Suite, with different capacities and pricing.
    """,
    version="1.0.0",
    contact={"name": "Travel API Support", "email": "api@travel-demo.com"},
)


class RoomInfo(BaseModel):
    """Available room with pricing information."""

    type: str = Field(..., description="Room type name", examples=["Standard Double", "Deluxe Suite"])
    price_per_night: int = Field(..., description="Price per night in USD", examples=[180, 350])
    total_price: int = Field(..., description="Total price for entire stay in USD", examples=[540, 1050])
    max_guests: int = Field(..., description="Maximum number of guests", examples=[2, 4])
    available: int = Field(..., description="Number of rooms available", examples=[5, 3])


class HotelSearchResult(BaseModel):
    """Hotel search result with rooms and pricing."""

    id: str = Field(..., description="Unique hotel identifier", examples=["HTL001", "HTL002"])
    name: str = Field(..., description="Hotel name", examples=["Le Marais Boutique Hotel", "Grand Hotel Opera"])
    city: str = Field(..., description="City location", examples=["Paris", "London"])
    address: str = Field(..., description="Full street address", examples=["25 Rue de Rivoli, 75004 Paris"])
    star_rating: int = Field(..., ge=1, le=5, description="Hotel star rating (1-5)", examples=[4, 5])
    description: str = Field(..., description="Hotel description")
    amenities: list[str] = Field(..., description="List of amenities", examples=[["Free WiFi", "Spa", "Restaurant"]])
    rating: float = Field(..., description="Guest rating (1.0-5.0)", examples=[4.6, 4.8])
    reviews_count: int = Field(..., description="Number of guest reviews", examples=[1247, 2891])
    rooms: list[RoomInfo] = Field(..., description="Available rooms with pricing")
    check_in: str = Field(..., description="Check-in date", examples=["2025-03-15"])
    check_out: str = Field(..., description="Check-out date", examples=["2025-03-18"])
    nights: int = Field(..., description="Number of nights", examples=[3])

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "id": "HTL001",
                    "name": "Le Marais Boutique Hotel",
                    "city": "Paris",
                    "address": "25 Rue de Rivoli, 75004 Paris",
                    "star_rating": 4,
                    "description": "Charming boutique hotel in the heart of Le Marais district",
                    "amenities": ["Free WiFi", "Breakfast included", "Air conditioning"],
                    "rating": 4.6,
                    "reviews_count": 1247,
                    "rooms": [
                        {"type": "Standard Double", "price_per_night": 180, "total_price": 540, "max_guests": 2, "available": 5}
                    ],
                    "check_in": "2025-03-15",
                    "check_out": "2025-03-18",
                    "nights": 3,
                }
            ]
        }
    }


class BookingRequest(BaseModel):
    """Request to book a hotel room."""

    hotel_id: str = Field(
        ...,
        description="Hotel ID from search results (e.g., HTL001)",
        examples=["HTL001", "HTL002"],
    )
    room_type: str = Field(
        ...,
        description="Room type name exactly as shown in search results",
        examples=["Standard Double", "Deluxe Room", "Suite"],
    )
    check_in: str = Field(
        ...,
        description="Check-in date in YYYY-MM-DD format",
        examples=["2025-03-15"],
    )
    check_out: str = Field(
        ...,
        description="Check-out date in YYYY-MM-DD format",
        examples=["2025-03-18"],
    )
    guests: int = Field(
        ...,
        ge=1,
        le=10,
        description="Number of guests (1-10)",
        examples=[2],
    )
    guest_name: str = Field(
        ...,
        description="Primary guest's full name",
        examples=["John Doe"],
    )
    email: str = Field(
        ...,
        description="Email address for booking confirmation",
        examples=["john.doe@example.com"],
    )
    special_requests: Optional[str] = Field(
        None,
        description="Optional special requests (e.g., late check-in, high floor)",
        examples=["Late check-in requested", "Room with a view please"],
    )

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "hotel_id": "HTL001",
                    "room_type": "Standard Double",
                    "check_in": "2025-03-15",
                    "check_out": "2025-03-18",
                    "guests": 2,
                    "guest_name": "John Doe",
                    "email": "john.doe@example.com",
                    "special_requests": "Late check-in requested",
                }
            ]
        }
    }


class BookingResponse(BaseModel):
    """Confirmed hotel booking details."""

    booking_id: str = Field(..., description="Unique booking reference", examples=["HBK-A1B2C3D4"])
    status: str = Field(..., description="Booking status", examples=["confirmed"])
    hotel_id: str = Field(..., description="Hotel ID", examples=["HTL001"])
    hotel_name: str = Field(..., description="Hotel name", examples=["Le Marais Boutique Hotel"])
    room_type: str = Field(..., description="Booked room type", examples=["Standard Double"])
    check_in: str = Field(..., description="Check-in date", examples=["2025-03-15"])
    check_out: str = Field(..., description="Check-out date", examples=["2025-03-18"])
    nights: int = Field(..., description="Number of nights", examples=[3])
    guests: int = Field(..., description="Number of guests", examples=[2])
    price_per_night: int = Field(..., description="Price per night in USD", examples=[180])
    total_price: int = Field(..., description="Total stay price in USD", examples=[540])
    guest_name: str = Field(..., description="Primary guest name", examples=["John Doe"])
    email: str = Field(..., description="Contact email", examples=["john.doe@example.com"])
    confirmation_code: str = Field(..., description="Confirmation code for check-in", examples=["HCONF-X1Y2Z3"])

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "booking_id": "HBK-A1B2C3D4",
                    "status": "confirmed",
                    "hotel_id": "HTL001",
                    "hotel_name": "Le Marais Boutique Hotel",
                    "room_type": "Standard Double",
                    "check_in": "2025-03-15",
                    "check_out": "2025-03-18",
                    "nights": 3,
                    "guests": 2,
                    "price_per_night": 180,
                    "total_price": 540,
                    "guest_name": "John Doe",
                    "email": "john.doe@example.com",
                    "confirmation_code": "HCONF-X1Y2Z3",
                }
            ]
        }
    }


@app.get("/", tags=["Info"])
def root():
    """Get service information and available endpoints."""
    return {
        "service": "Hotel Service",
        "version": "1.0.0",
        "description": "Search and book hotels worldwide",
        "endpoints": [
            {"path": "/hotels/search", "method": "GET", "description": "Search for hotels"},
            {"path": "/hotels/{hotel_id}", "method": "GET", "description": "Get hotel details"},
            {"path": "/hotels/book", "method": "POST", "description": "Book a room"},
            {"path": "/bookings/{booking_id}", "method": "GET", "description": "Get booking details"},
            {"path": "/cities", "method": "GET", "description": "List available cities"},
        ],
    }


@app.get(
    "/hotels/search",
    response_model=list[HotelSearchResult],
    tags=["Hotels"],
    summary="Search for available hotels",
    response_description="List of hotels with available rooms, sorted by rating (highest first)",
)
def search_hotels(
    city: str = Query(
        ...,
        description="City name. Supported cities: Paris, London, Tokyo, Rome, Barcelona",
        examples=["Paris", "London", "Tokyo"],
    ),
    check_in: str = Query(
        ...,
        description="Check-in date in YYYY-MM-DD format",
        examples=["2025-03-15", "2025-04-20"],
    ),
    check_out: str = Query(
        ...,
        description="Check-out date in YYYY-MM-DD format",
        examples=["2025-03-18", "2025-04-25"],
    ),
    guests: int = Query(
        1,
        ge=1,
        le=10,
        description="Number of guests. Only rooms that can accommodate this many guests will be shown.",
        examples=[1, 2, 4],
    ),
    min_stars: Optional[int] = Query(
        None,
        ge=1,
        le=5,
        description="Minimum star rating (1-5). Use 4 or 5 for upscale hotels.",
        examples=[3, 4, 5],
    ),
    max_price: Optional[int] = Query(
        None,
        description="Maximum price per night in USD. Filters out expensive rooms.",
        examples=[200, 300, 500],
    ),
):
    """
    Search for available hotels in a city.

    **How to use:**
    1. Specify the city name (e.g., Paris, London)
    2. Provide check-in and check-out dates
    3. Specify number of guests
    4. Optionally filter by star rating or max price

    **Returns:**
    - List of hotels with available rooms
    - Room prices are shown per night AND total for the stay
    - Results sorted by guest rating (highest first)

    **Example:**
    Search hotels in Paris for 2 guests, 3 nights:
    ```
    GET /hotels/search?city=Paris&check_in=2025-03-15&check_out=2025-03-18&guests=2
    ```

    **Price Ranges by City:**
    - Paris: $65/night (budget) to $1,500/night (luxury)
    - London: $195/night to $480/night
    - Tokyo: $120/night to $200/night
    - Rome: $165/night to $380/night
    - Barcelona: $140/night to $320/night
    """
    # Calculate number of nights
    try:
        check_in_date = datetime.strptime(check_in, "%Y-%m-%d")
        check_out_date = datetime.strptime(check_out, "%Y-%m-%d")
        nights = (check_out_date - check_in_date).days
        if nights <= 0:
            raise HTTPException(status_code=400, detail="Check-out date must be after check-in date")
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid date format. Use YYYY-MM-DD (e.g., 2025-03-15)")

    results = []
    city_lower = city.lower()

    for hotel in HOTELS:
        if hotel["city"].lower() != city_lower:
            continue

        if min_stars and hotel["star_rating"] < min_stars:
            continue

        # Filter rooms by guest capacity and price
        available_rooms = []
        for room in hotel["rooms"]:
            if room["max_guests"] >= guests and room["available"] > 0:
                if max_price and room["price_per_night"] > max_price:
                    continue
                available_rooms.append(
                    RoomInfo(
                        type=room["type"],
                        price_per_night=room["price_per_night"],
                        total_price=room["price_per_night"] * nights,
                        max_guests=room["max_guests"],
                        available=room["available"],
                    )
                )

        if available_rooms:
            results.append(
                HotelSearchResult(
                    id=hotel["id"],
                    name=hotel["name"],
                    city=hotel["city"],
                    address=hotel["address"],
                    star_rating=hotel["star_rating"],
                    description=hotel["description"],
                    amenities=hotel["amenities"],
                    rating=hotel["rating"],
                    reviews_count=hotel["reviews_count"],
                    rooms=sorted(available_rooms, key=lambda x: x.price_per_night),
                    check_in=check_in,
                    check_out=check_out,
                    nights=nights,
                )
            )

    return sorted(results, key=lambda x: x.rating, reverse=True)


@app.get(
    "/hotels/{hotel_id}",
    tags=["Hotels"],
    summary="Get hotel details",
    response_description="Complete hotel information with all room types",
)
def get_hotel(
    hotel_id: str = Path(
        ...,
        description="Hotel ID from search results (e.g., HTL001)",
        examples=["HTL001", "HTL002"],
    ),
):
    """
    Get detailed information about a specific hotel.

    **Returns:**
    - Complete hotel details
    - All room types with base pricing
    - Full amenity list
    - Guest rating and reviews

    **Example:**
    ```
    GET /hotels/HTL001
    ```
    """
    hotel = next((h for h in HOTELS if h["id"] == hotel_id), None)
    if not hotel:
        raise HTTPException(status_code=404, detail=f"Hotel not found: {hotel_id}")
    return hotel


@app.post(
    "/hotels/book",
    response_model=BookingResponse,
    tags=["Bookings"],
    summary="Book a hotel room",
    response_description="Confirmed booking with confirmation code",
)
def book_hotel(
    booking: BookingRequest = Body(
        ...,
        examples=[
            {
                "hotel_id": "HTL001",
                "room_type": "Standard Double",
                "check_in": "2025-03-15",
                "check_out": "2025-03-18",
                "guests": 2,
                "guest_name": "John Doe",
                "email": "john.doe@example.com",
                "special_requests": "Late check-in requested",
            }
        ],
    ),
):
    """
    Book a hotel room.

    **Required information:**
    - `hotel_id`: Get this from /hotels/search results
    - `room_type`: Exact room type name from search results
    - `check_in` / `check_out`: Stay dates in YYYY-MM-DD format
    - `guests`: Number of guests staying
    - `guest_name`: Primary guest's full name
    - `email`: For booking confirmation

    **Optional:**
    - `special_requests`: Any special requests (late check-in, room preferences, etc.)

    **Returns:**
    - `booking_id`: Your booking reference (e.g., HBK-A1B2C3D4)
    - `confirmation_code`: Use this at check-in (e.g., HCONF-X1Y2Z3)
    - `total_price`: Final price for entire stay

    **Example Request:**
    ```json
    {
        "hotel_id": "HTL001",
        "room_type": "Standard Double",
        "check_in": "2025-03-15",
        "check_out": "2025-03-18",
        "guests": 2,
        "guest_name": "John Doe",
        "email": "john.doe@example.com"
    }
    ```
    """
    hotel = next((h for h in HOTELS if h["id"] == booking.hotel_id), None)
    if not hotel:
        raise HTTPException(status_code=404, detail=f"Hotel not found: {booking.hotel_id}")

    room = next((r for r in hotel["rooms"] if r["type"] == booking.room_type), None)
    if not room:
        available_types = [r["type"] for r in hotel["rooms"]]
        raise HTTPException(
            status_code=404,
            detail=f"Room type '{booking.room_type}' not found. Available types: {', '.join(available_types)}",
        )

    if room["available"] <= 0:
        raise HTTPException(status_code=400, detail="No rooms of this type available")

    if room["max_guests"] < booking.guests:
        raise HTTPException(
            status_code=400,
            detail=f"Room can only accommodate {room['max_guests']} guests. Requested: {booking.guests}",
        )

    # Calculate nights and total price
    try:
        check_in_date = datetime.strptime(booking.check_in, "%Y-%m-%d")
        check_out_date = datetime.strptime(booking.check_out, "%Y-%m-%d")
        nights = (check_out_date - check_in_date).days
        if nights <= 0:
            raise HTTPException(status_code=400, detail="Check-out must be after check-in")
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid date format. Use YYYY-MM-DD")

    total_price = room["price_per_night"] * nights

    booking_id = f"HBK-{uuid.uuid4().hex[:8].upper()}"
    confirmation_code = f"HCONF-{uuid.uuid4().hex[:6].upper()}"

    booking_record = {
        "booking_id": booking_id,
        "status": "confirmed",
        "hotel_id": booking.hotel_id,
        "hotel_name": hotel["name"],
        "room_type": booking.room_type,
        "check_in": booking.check_in,
        "check_out": booking.check_out,
        "nights": nights,
        "guests": booking.guests,
        "price_per_night": room["price_per_night"],
        "total_price": total_price,
        "guest_name": booking.guest_name,
        "email": booking.email,
        "special_requests": booking.special_requests,
        "confirmation_code": confirmation_code,
        "created_at": datetime.now().isoformat(),
    }

    bookings[booking_id] = booking_record

    # Update room availability
    room["available"] -= 1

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
        description="Booking ID received when booking was created (e.g., HBK-A1B2C3D4)",
        examples=["HBK-A1B2C3D4"],
    ),
):
    """
    Retrieve details of an existing hotel booking.

    **Use this to:**
    - View booking confirmation details
    - Get the confirmation code for check-in
    - Verify stay dates and room type

    **Example:**
    ```
    GET /bookings/HBK-A1B2C3D4
    ```
    """
    if booking_id not in bookings:
        raise HTTPException(status_code=404, detail=f"Booking not found: {booking_id}")
    return bookings[booking_id]


@app.get(
    "/cities",
    tags=["Info"],
    summary="List available cities",
    response_description="List of cities with hotels",
)
def list_cities():
    """
    List all cities with available hotels.

    **Currently supported cities:**
    - Paris (France) - 3 hotels
    - London (UK) - 2 hotels
    - Tokyo (Japan) - 1 hotel
    - Rome (Italy) - 1 hotel
    - Barcelona (Spain) - 1 hotel
    """
    cities = list(set(h["city"] for h in HOTELS))
    return {"cities": sorted(cities)}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8002)
