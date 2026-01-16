"""Activity Service API - Search and book tours, activities, and experiences."""

from fastapi import FastAPI, HTTPException, Query, Path, Body
from pydantic import BaseModel, Field
from typing import Optional, Literal
from datetime import datetime
import uuid

from data import ACTIVITIES, CATEGORIES, bookings

app = FastAPI(
    title="Activity Service API",
    description="""
## Tours, Activities & Experiences Service

Discover and book tours, activities, and local experiences at your destination.

### Key Features
- **Search Activities**: Find tours and experiences by city, category, and date
- **Category Filtering**: Art, Food, Culture, Adventure
- **Book Experiences**: Reserve spots and receive instant confirmation
- **Group Pricing**: See total cost for your group

### Activity Categories

| Category | Description | Examples |
|----------|-------------|----------|
| **Art** | Museums, galleries, photography | Louvre Tour, Night Photography |
| **Food** | Cooking classes, food tours, dining | Cooking Class, Wine Tasting |
| **Culture** | Historical sites, walking tours | Tower of London, Colosseum |
| **Adventure** | Outdoor activities, scenic views | Eiffel Tower Summit |

### Supported Cities
- **Paris**: 5 activities (Louvre, Eiffel Tower, Cooking Class, Seine Cruise, Montmartre)
- **London**: 3 activities (Tower of London, Harry Potter, Pub Tour)
- **Tokyo**: 2 activities (Sushi Making, Night Photography)
- **Rome**: 2 activities (Colosseum Underground, Pasta with Grandma)
- **Barcelona**: 2 activities (Sagrada Familia, Tapas Tour)

### Price Range
$35 - $120 per person depending on activity and duration
    """,
    version="1.0.0",
    contact={"name": "Travel API Support", "email": "api@travel-demo.com"},
)


class ActivitySearchResult(BaseModel):
    """Activity search result with pricing and availability."""

    id: str = Field(..., description="Unique activity identifier", examples=["ACT001", "ACT003"])
    name: str = Field(..., description="Activity name", examples=["Louvre Museum Guided Tour", "French Cooking Class"])
    city: str = Field(..., description="City location", examples=["Paris", "London"])
    category: str = Field(..., description="Activity category", examples=["Art", "Food", "Culture", "Adventure"])
    description: str = Field(..., description="Detailed activity description")
    duration_hours: float = Field(..., description="Duration in hours", examples=[3.0, 4.0, 2.5])
    price_per_person: int = Field(..., description="Price per person in USD", examples=[65, 95, 120])
    available_slots: int = Field(..., description="Available spots remaining", examples=[8, 6, 15])
    meeting_point: str = Field(..., description="Where to meet for the activity", examples=["Louvre Pyramid, Main Entrance"])
    includes: list[str] = Field(..., description="What's included", examples=[["Skip-the-line entry", "Professional guide"]])
    languages: list[str] = Field(..., description="Available languages", examples=[["English", "French", "Spanish"]])
    rating: float = Field(..., description="Guest rating (1.0-5.0)", examples=[4.8, 4.9])
    reviews_count: int = Field(..., description="Number of reviews", examples=[2341, 892])
    times: list[str] = Field(..., description="Available start times", examples=[["09:00", "14:00"]])
    date: str = Field(..., description="Activity date", examples=["2025-03-16"])
    total_price_for_group: Optional[int] = Field(None, description="Total price for all participants", examples=[130, 190])

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "id": "ACT001",
                    "name": "Louvre Museum Guided Tour",
                    "city": "Paris",
                    "category": "Art",
                    "description": "Skip-the-line guided tour of the world's largest art museum. See the Mona Lisa, Venus de Milo, and more.",
                    "duration_hours": 3.0,
                    "price_per_person": 65,
                    "available_slots": 8,
                    "meeting_point": "Louvre Pyramid, Main Entrance",
                    "includes": ["Skip-the-line entry", "Professional guide", "Headsets"],
                    "languages": ["English", "French", "Spanish"],
                    "rating": 4.8,
                    "reviews_count": 2341,
                    "times": ["09:00", "14:00"],
                    "date": "2025-03-16",
                    "total_price_for_group": 130,
                }
            ]
        }
    }


class BookingRequest(BaseModel):
    """Request to book an activity."""

    activity_id: str = Field(
        ...,
        description="Activity ID from search results (e.g., ACT001)",
        examples=["ACT001", "ACT003"],
    )
    date: str = Field(
        ...,
        description="Activity date in YYYY-MM-DD format",
        examples=["2025-03-16", "2025-03-17"],
    )
    time: str = Field(
        ...,
        description="Start time from available times in search results (e.g., '09:00', '14:00')",
        examples=["09:00", "14:00", "10:00"],
    )
    participants: int = Field(
        ...,
        ge=1,
        le=20,
        description="Number of participants (1-20)",
        examples=[2, 4],
    )
    participant_name: str = Field(
        ...,
        description="Primary participant's full name",
        examples=["John Doe"],
    )
    email: str = Field(
        ...,
        description="Email address for booking confirmation",
        examples=["john.doe@example.com"],
    )
    phone: Optional[str] = Field(
        None,
        description="Optional contact phone number",
        examples=["+1-555-123-4567"],
    )

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "activity_id": "ACT001",
                    "date": "2025-03-16",
                    "time": "09:00",
                    "participants": 2,
                    "participant_name": "John Doe",
                    "email": "john.doe@example.com",
                    "phone": "+1-555-123-4567",
                }
            ]
        }
    }


class BookingResponse(BaseModel):
    """Confirmed activity booking details."""

    booking_id: str = Field(..., description="Unique booking reference", examples=["ABK-A1B2C3D4"])
    status: str = Field(..., description="Booking status", examples=["confirmed"])
    activity_id: str = Field(..., description="Activity ID", examples=["ACT001"])
    activity_name: str = Field(..., description="Activity name", examples=["Louvre Museum Guided Tour"])
    date: str = Field(..., description="Activity date", examples=["2025-03-16"])
    time: str = Field(..., description="Start time", examples=["09:00"])
    participants: int = Field(..., description="Number of participants", examples=[2])
    price_per_person: int = Field(..., description="Price per person in USD", examples=[65])
    total_price: int = Field(..., description="Total price for all participants", examples=[130])
    meeting_point: str = Field(..., description="Where to meet", examples=["Louvre Pyramid, Main Entrance"])
    participant_name: str = Field(..., description="Primary participant name", examples=["John Doe"])
    email: str = Field(..., description="Contact email", examples=["john.doe@example.com"])
    confirmation_code: str = Field(..., description="Confirmation code to show at meeting point", examples=["ACONF-X1Y2Z3"])

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "booking_id": "ABK-A1B2C3D4",
                    "status": "confirmed",
                    "activity_id": "ACT001",
                    "activity_name": "Louvre Museum Guided Tour",
                    "date": "2025-03-16",
                    "time": "09:00",
                    "participants": 2,
                    "price_per_person": 65,
                    "total_price": 130,
                    "meeting_point": "Louvre Pyramid, Main Entrance",
                    "participant_name": "John Doe",
                    "email": "john.doe@example.com",
                    "confirmation_code": "ACONF-X1Y2Z3",
                }
            ]
        }
    }


@app.get("/", tags=["Info"])
def root():
    """Get service information and available endpoints."""
    return {
        "service": "Activity Service",
        "version": "1.0.0",
        "description": "Search and book tours, activities, and experiences",
        "endpoints": [
            {"path": "/activities/search", "method": "GET", "description": "Search for activities"},
            {"path": "/activities/{activity_id}", "method": "GET", "description": "Get activity details"},
            {"path": "/activities/book", "method": "POST", "description": "Book an activity"},
            {"path": "/bookings/{booking_id}", "method": "GET", "description": "Get booking details"},
            {"path": "/categories", "method": "GET", "description": "List activity categories"},
            {"path": "/cities", "method": "GET", "description": "List available cities"},
        ],
    }


@app.get(
    "/activities/search",
    response_model=list[ActivitySearchResult],
    tags=["Activities"],
    summary="Search for activities and tours",
    response_description="List of available activities sorted by rating (highest first)",
)
def search_activities(
    city: str = Query(
        ...,
        description="City name. Supported: Paris, London, Tokyo, Rome, Barcelona",
        examples=["Paris", "London", "Tokyo"],
    ),
    date: str = Query(
        ...,
        description="Activity date in YYYY-MM-DD format",
        examples=["2025-03-16", "2025-03-17"],
    ),
    category: Optional[str] = Query(
        None,
        description="Filter by category: Art (museums, galleries), Food (cooking, tours), Culture (history, walking tours), Adventure (outdoor, scenic)",
        examples=["Art", "Food", "Culture", "Adventure"],
    ),
    participants: int = Query(
        1,
        ge=1,
        le=20,
        description="Number of participants. Only activities with enough spots will be shown.",
        examples=[1, 2, 4],
    ),
    max_price: Optional[int] = Query(
        None,
        description="Maximum price per person in USD",
        examples=[50, 75, 100],
    ),
):
    """
    Search for available activities and tours in a city.

    **How to use:**
    1. Specify the city name
    2. Provide the activity date
    3. Optionally filter by category, participants, or max price

    **Returns:**
    - List of activities with pricing, times, and availability
    - Includes what's included and meeting point
    - Results sorted by rating (highest first)

    **Example:**
    Search for food activities in Paris for 2 people:
    ```
    GET /activities/search?city=Paris&date=2025-03-16&category=Food&participants=2
    ```

    **Popular Activities by City:**

    **Paris:**
    - Louvre Museum Guided Tour (Art, $65, 3 hrs)
    - French Cooking Class (Food, $95, 4 hrs)
    - Seine River Dinner Cruise (Food, $120, 2.5 hrs)
    - Eiffel Tower Summit (Adventure, $55, 2 hrs)

    **London:**
    - Harry Potter Studio Tour (Culture, $85, 4 hrs)
    - Tower of London (Culture, $45, 3 hrs)

    **Tokyo:**
    - Sushi Making Class (Food, $80, 3 hrs)
    - Night Photography Tour (Art, $75, 3 hrs)
    """
    city_lower = city.lower()

    if category and category not in CATEGORIES:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid category '{category}'. Choose from: {', '.join(CATEGORIES)}",
        )

    results = []
    for activity in ACTIVITIES:
        if activity["city"].lower() != city_lower:
            continue

        if category and activity["category"] != category:
            continue

        if activity["available_slots"] < participants:
            continue

        if max_price and activity["price_per_person"] > max_price:
            continue

        results.append(
            ActivitySearchResult(
                id=activity["id"],
                name=activity["name"],
                city=activity["city"],
                category=activity["category"],
                description=activity["description"],
                duration_hours=activity["duration_hours"],
                price_per_person=activity["price_per_person"],
                available_slots=activity["available_slots"],
                meeting_point=activity["meeting_point"],
                includes=activity["includes"],
                languages=activity["languages"],
                rating=activity["rating"],
                reviews_count=activity["reviews_count"],
                times=activity["times"],
                date=date,
                total_price_for_group=activity["price_per_person"] * participants,
            )
        )

    return sorted(results, key=lambda x: x.rating, reverse=True)


@app.get(
    "/activities/{activity_id}",
    tags=["Activities"],
    summary="Get activity details",
    response_description="Complete activity information",
)
def get_activity(
    activity_id: str = Path(
        ...,
        description="Activity ID from search results (e.g., ACT001)",
        examples=["ACT001", "ACT003", "ACT007"],
    ),
):
    """
    Get detailed information about a specific activity.

    **Returns:**
    - Complete activity details
    - All available times
    - What's included
    - Meeting point information
    - Available languages

    **Example:**
    ```
    GET /activities/ACT001
    ```
    """
    activity = next((a for a in ACTIVITIES if a["id"] == activity_id), None)
    if not activity:
        raise HTTPException(status_code=404, detail=f"Activity not found: {activity_id}")
    return activity


@app.post(
    "/activities/book",
    response_model=BookingResponse,
    tags=["Bookings"],
    summary="Book an activity",
    response_description="Confirmed booking with meeting point and confirmation code",
)
def book_activity(
    booking: BookingRequest = Body(
        ...,
        examples=[
            {
                "activity_id": "ACT001",
                "date": "2025-03-16",
                "time": "09:00",
                "participants": 2,
                "participant_name": "John Doe",
                "email": "john.doe@example.com",
            }
        ],
    ),
):
    """
    Book an activity for the specified participants.

    **Required information:**
    - `activity_id`: Get this from /activities/search results
    - `date`: Activity date in YYYY-MM-DD format
    - `time`: Must be one of the available times from search results
    - `participants`: Number of people attending
    - `participant_name`: Primary participant's full name
    - `email`: For booking confirmation

    **Returns:**
    - `booking_id`: Your booking reference (e.g., ABK-A1B2C3D4)
    - `confirmation_code`: Show this at the meeting point (e.g., ACONF-X1Y2Z3)
    - `meeting_point`: Where to go for the activity
    - `total_price`: Final price for all participants

    **Example Request:**
    ```json
    {
        "activity_id": "ACT001",
        "date": "2025-03-16",
        "time": "09:00",
        "participants": 2,
        "participant_name": "John Doe",
        "email": "john.doe@example.com"
    }
    ```

    **Important:**
    - Arrive 10-15 minutes before the start time
    - Bring a printed or digital confirmation code
    - Check the activity details for what to wear/bring
    """
    activity = next((a for a in ACTIVITIES if a["id"] == booking.activity_id), None)
    if not activity:
        raise HTTPException(status_code=404, detail=f"Activity not found: {booking.activity_id}")

    if activity["available_slots"] < booking.participants:
        raise HTTPException(
            status_code=400,
            detail=f"Not enough slots available. Requested: {booking.participants}, Available: {activity['available_slots']}",
        )

    if booking.time not in activity["times"]:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid time '{booking.time}'. Available times: {', '.join(activity['times'])}",
        )

    total_price = activity["price_per_person"] * booking.participants

    booking_id = f"ABK-{uuid.uuid4().hex[:8].upper()}"
    confirmation_code = f"ACONF-{uuid.uuid4().hex[:6].upper()}"

    booking_record = {
        "booking_id": booking_id,
        "status": "confirmed",
        "activity_id": booking.activity_id,
        "activity_name": activity["name"],
        "date": booking.date,
        "time": booking.time,
        "participants": booking.participants,
        "price_per_person": activity["price_per_person"],
        "total_price": total_price,
        "meeting_point": activity["meeting_point"],
        "participant_name": booking.participant_name,
        "email": booking.email,
        "phone": booking.phone,
        "confirmation_code": confirmation_code,
        "created_at": datetime.now().isoformat(),
    }

    bookings[booking_id] = booking_record

    # Update available slots
    activity["available_slots"] -= booking.participants

    return BookingResponse(**booking_record)


@app.get(
    "/bookings/{booking_id}",
    tags=["Bookings"],
    summary="Get booking details",
    response_description="Complete booking information with meeting point",
)
def get_booking(
    booking_id: str = Path(
        ...,
        description="Booking ID received when booking was created (e.g., ABK-A1B2C3D4)",
        examples=["ABK-A1B2C3D4"],
    ),
):
    """
    Retrieve details of an existing activity booking.

    **Use this to:**
    - View booking confirmation details
    - Get the meeting point and confirmation code
    - Verify activity date and time

    **Example:**
    ```
    GET /bookings/ABK-A1B2C3D4
    ```
    """
    if booking_id not in bookings:
        raise HTTPException(status_code=404, detail=f"Booking not found: {booking_id}")
    return bookings[booking_id]


@app.get(
    "/categories",
    tags=["Info"],
    summary="List activity categories",
    response_description="List of all activity categories",
)
def list_categories():
    """
    List all activity categories.

    **Categories:**
    - **Art**: Museums, galleries, photography tours
    - **Food**: Cooking classes, food tours, wine tastings
    - **Culture**: Historical sites, walking tours, local experiences
    - **Adventure**: Outdoor activities, scenic viewpoints, active tours
    """
    return {
        "categories": CATEGORIES,
        "descriptions": {
            "Art": "Museums, galleries, photography tours",
            "Food": "Cooking classes, food tours, wine tastings",
            "Culture": "Historical sites, walking tours, local experiences",
            "Adventure": "Outdoor activities, scenic viewpoints, active tours",
        },
    }


@app.get(
    "/cities",
    tags=["Info"],
    summary="List available cities",
    response_description="List of cities with activities",
)
def list_cities():
    """
    List all cities with available activities.

    **Currently supported:**
    - Paris (5 activities)
    - London (3 activities)
    - Tokyo (2 activities)
    - Rome (2 activities)
    - Barcelona (2 activities)
    """
    cities = list(set(a["city"] for a in ACTIVITIES))
    return {"cities": sorted(cities)}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8003)
