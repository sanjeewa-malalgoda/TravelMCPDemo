# Itinerary Service API

Orchestration service that creates complete travel itineraries by combining flights, hotels, and activities.

**Base URL:** `http://localhost:8004`

This is the **key service for AI agents** - it provides high-level trip planning capabilities that coordinate all other services.

## Endpoints

### POST /itineraries/search-trip

**AI-Powered Trip Search** - Search for complete trip packages matching criteria.

This is the primary endpoint for AI agents to discover travel options. It queries all services and returns curated packages.

**Request Body:**
```json
{
  "origin": "JFK",
  "destination": "CDG",
  "departure_date": "2025-03-15",
  "return_date": "2025-03-18",
  "travelers": 2,
  "budget": 3000,
  "trip_style": "romantic"
}
```

**Parameters:**
| Name | Type | Required | Description |
|------|------|----------|-------------|
| origin | string | Yes | Origin airport code |
| destination | string | Yes | Destination airport code |
| departure_date | string | Yes | Departure date (YYYY-MM-DD) |
| return_date | string | Yes | Return date (YYYY-MM-DD) |
| travelers | int | Yes | Number of travelers |
| budget | float | No | Maximum total budget |
| trip_style | string | No | Trip style preference |

**Trip Styles:**
| Style | Description | Hotel Min Stars | Activity Focus |
|-------|-------------|-----------------|----------------|
| romantic | Couples getaway | 4 | Food, Art |
| adventure | Thrill-seekers | 3 | Adventure |
| cultural | History & art lovers | 3 | Culture, Art |
| foodie | Culinary focused | 4 | Food |
| budget | Cost-conscious | 2 | Culture |

**Example Request:**
```bash
curl -X POST "http://localhost:8004/itineraries/search-trip" \
  -H "Content-Type: application/json" \
  -d '{
    "origin": "JFK",
    "destination": "CDG",
    "departure_date": "2025-03-15",
    "return_date": "2025-03-18",
    "travelers": 2,
    "budget": 3000,
    "trip_style": "romantic"
  }'
```

**Example Response:**
```json
{
  "search_criteria": {
    "origin": "JFK",
    "destination": "CDG",
    "departure_date": "2025-03-15",
    "return_date": "2025-03-18",
    "travelers": 2,
    "budget": 3000,
    "trip_style": "romantic"
  },
  "flights": {
    "outbound": [...],
    "return": [...]
  },
  "hotels": [...],
  "activities": [...],
  "recommended_packages": [
    {
      "name": "Budget Friendly",
      "total_price": 2150,
      "breakdown": {
        "flights": 1560,
        "hotel": 540,
        "activities": 50
      },
      "outbound_flight": {
        "id": "FL003",
        "flight_number": "DL200",
        "price": 780
      },
      "return_flight": {
        "id": "FL010",
        "flight_number": "AF002",
        "price": 780
      },
      "hotel": {
        "id": "HTL001",
        "name": "Le Marais Boutique Hotel",
        "room_type": "Standard Double",
        "total_price": 540
      },
      "activities": [...]
    },
    {
      "name": "Premium Experience",
      "total_price": 5800,
      ...
    }
  ]
}
```

---

### POST /itineraries/create

**Book Complete Itinerary** - Book all components in a single transaction.

This endpoint takes booking details for flights, hotels, and activities, then books everything and returns a unified itinerary.

**Request Body:**
```json
{
  "traveler_name": "John Doe",
  "email": "john@example.com",
  "outbound_flight": {
    "flight_id": "FL001",
    "date": "2025-03-15",
    "passengers": 2,
    "cabin_class": "economy"
  },
  "return_flight": {
    "flight_id": "FL010",
    "date": "2025-03-18",
    "passengers": 2,
    "cabin_class": "economy"
  },
  "hotel": {
    "hotel_id": "HTL001",
    "room_type": "Standard Double",
    "check_in": "2025-03-15",
    "check_out": "2025-03-18",
    "guests": 2
  },
  "activities": [
    {
      "activity_id": "ACT001",
      "date": "2025-03-16",
      "time": "09:00",
      "participants": 2
    },
    {
      "activity_id": "ACT002",
      "date": "2025-03-17",
      "time": "20:30",
      "participants": 2
    }
  ]
}
```

**Example Response:**
```json
{
  "itinerary_id": "ITN-A1B2C3D4",
  "status": "confirmed",
  "traveler_name": "John Doe",
  "email": "john@example.com",
  "items": [
    {
      "type": "flight_outbound",
      "booking_id": "BK-X1Y2Z3",
      "confirmation_code": "CONF-ABC123",
      "details": {
        "flight_number": "AF001",
        "origin": "JFK",
        "destination": "CDG",
        "date": "2025-03-15",
        "cabin_class": "economy"
      },
      "price": 1300
    },
    {
      "type": "flight_return",
      "booking_id": "BK-X4Y5Z6",
      "confirmation_code": "CONF-DEF456",
      "details": {...},
      "price": 1360
    },
    {
      "type": "hotel",
      "booking_id": "HBK-A1B2C3",
      "confirmation_code": "HCONF-GHI789",
      "details": {
        "hotel_name": "Le Marais Boutique Hotel",
        "room_type": "Standard Double",
        "check_in": "2025-03-15",
        "check_out": "2025-03-18",
        "nights": 3
      },
      "price": 540
    },
    {
      "type": "activity",
      "booking_id": "ABK-D4E5F6",
      "confirmation_code": "ACONF-JKL012",
      "details": {
        "activity_name": "Louvre Museum Guided Tour",
        "date": "2025-03-16",
        "time": "09:00",
        "meeting_point": "Louvre Pyramid, Main Entrance"
      },
      "price": 130
    }
  ],
  "total_price": 3330,
  "created_at": "2025-03-10T14:30:00"
}
```

---

### GET /itineraries/{itinerary_id}

Retrieve a complete itinerary with all booking details.

---

### GET /itineraries

List all itineraries. Optionally filter by email.

**Parameters:**
| Name | Type | Required | Description |
|------|------|----------|-------------|
| email | string | No | Filter by traveler email |

---

### GET /templates

Get available trip style templates.

**Example Response:**
```json
{
  "templates": {
    "romantic": {
      "name": "Romantic Getaway",
      "description": "Perfect for couples seeking romance and fine dining",
      "recommended_activities": ["Food", "Art"],
      "hotel_min_stars": 4
    },
    "adventure": {...},
    "cultural": {...},
    "foodie": {...},
    "budget": {...}
  }
}
```

## AI Agent Workflow

This is how an AI agent should use the Itinerary Service:

### Step 1: Search for Trip Options
```
Agent: "I'll search for trip options matching your preferences"
Call: POST /itineraries/search-trip
```

### Step 2: Present Options to User
```
Agent: "I found 2 package options:
  1. Budget Friendly - $2,150 total
  2. Premium Experience - $5,800 total

  Which would you prefer?"
```

### Step 3: Book Selected Package
```
Agent: "I'll book the Budget Friendly package for you"
Call: POST /itineraries/create
```

### Step 4: Confirm to User
```
Agent: "Your trip is booked! Here are your confirmations:
  - Flight: CONF-ABC123
  - Hotel: HCONF-GHI789
  - Louvre Tour: ACONF-JKL012

  Total: $2,150"
```

## Error Handling

The create endpoint handles partial failures gracefully:

- **status: "confirmed"** - All bookings succeeded
- **status: "partial"** - Some bookings failed, check `errors` field

```json
{
  "itinerary_id": "ITN-A1B2C3D4",
  "status": "partial",
  "items": [...],
  "errors": [
    "Activity booking failed: Not enough slots available"
  ]
}
```

## Dependencies

This service requires the other services to be running:
- Flight Service (port 8001)
- Hotel Service (port 8002)
- Activity Service (port 8003)
