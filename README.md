# Travel Domain Agent Demo

A complete demo project showcasing AI-powered travel planning using microservices exposed via REST APIs. These APIs can be converted to MCP (Model Context Protocol) tools via a gateway, enabling AI agents like Claude to autonomously plan and book trips.

## Architecture

```
┌─────────────────────────────────────────────────────────────────────────┐
│                           USER / AI AGENT                                │
│                     (Claude, GPT, or other LLM)                         │
└─────────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                            MCP GATEWAY                                   │
│              Converts REST APIs ──► MCP Tool Definitions                 │
└─────────────────────────────────────────────────────────────────────────┘
                                    │
        ┌───────────────┬───────────┼───────────┬───────────────┐
        ▼               ▼           ▼           ▼               ▼
┌───────────────┐ ┌───────────────┐ ┌───────────────┐ ┌───────────────┐
│ Flight Service│ │ Hotel Service │ │Activity Svc   │ │Itinerary Svc  │
│   Port: 8001  │ │   Port: 8002  │ │  Port: 8003   │ │  Port: 8004   │
└───────────────┘ └───────────────┘ └───────────────┘ └───────────────┘
```

## Use Case: AI Travel Planner

An AI agent that helps users plan complete trips by:
1. Searching for flights between cities
2. Finding hotels at the destination
3. Discovering local activities and tours
4. **Creating complete itineraries** (orchestrates all services)
5. Booking everything in one transaction

### Example Agent Conversation

```
User: "Plan a romantic 3-day trip to Paris from New York for 2 people.
       Budget around $3000. We love art and food."

Agent: I'll search for trip packages matching your preferences.
       [Calls: POST /itineraries/search-trip]

Agent: I found a great option within budget:

       ✈️ Flights: Delta DL200, JFK → CDG (economy): $1,040
       🏨 Hotel: Le Marais Boutique Hotel, 3 nights: $540
       🎨 Activity: Louvre Museum Tour: $130

       Total: $1,710 - well under your $3000 budget!

User: "Perfect! Book it. My name is John Smith, email john@example.com"

Agent: [Calls: POST /itineraries/create]

Agent: Your romantic Paris trip is booked! Confirmations:
       - Flight: CONF-ABC123
       - Hotel: HCONF-GHI789
       - Activity: ACONF-JKL012

       Total: $1,710
```

## Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Start All Services

```bash
python run_all.py
```

This starts all four services with auto-reload enabled.

### 3. Access API Documentation

Each service has interactive Swagger UI with full OpenAPI specs:

| Service | Port | Swagger UI | OpenAPI JSON |
|---------|------|------------|--------------|
| Flight | 8001 | http://localhost:8001/docs | http://localhost:8001/openapi.json |
| Hotel | 8002 | http://localhost:8002/docs | http://localhost:8002/openapi.json |
| Activity | 8003 | http://localhost:8003/docs | http://localhost:8003/openapi.json |
| Itinerary | 8004 | http://localhost:8004/docs | http://localhost:8004/openapi.json |

## Services

### Flight Service (Port 8001)
Search and book flights between major airports.

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/flights/search` | GET | Search flights by origin, destination, date |
| `/flights/{id}` | GET | Get flight details |
| `/flights/book` | POST | Book a flight |
| `/bookings/{id}` | GET | Get booking details |
| `/airports` | GET | List all airports |

**Airports**: JFK, LAX, CDG, LHR, NRT, FCO, BCN

### Hotel Service (Port 8002)
Search and book hotels worldwide.

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/hotels/search` | GET | Search hotels by city, dates, guests |
| `/hotels/{id}` | GET | Get hotel details |
| `/hotels/book` | POST | Book a room |
| `/bookings/{id}` | GET | Get booking details |
| `/cities` | GET | List available cities |

**Cities**: Paris, London, Tokyo, Rome, Barcelona

### Activity Service (Port 8003)
Search and book tours, activities, and experiences.

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/activities/search` | GET | Search activities by city, category, date |
| `/activities/{id}` | GET | Get activity details |
| `/activities/book` | POST | Book an activity |
| `/bookings/{id}` | GET | Get booking details |
| `/categories` | GET | List categories |

**Categories**: Art, Food, Culture, Adventure

### Itinerary Service (Port 8004) ⭐
**The orchestration service for AI agents** - combines all services to create complete trip packages.

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/itineraries/search-trip` | POST | Search complete trip packages |
| `/itineraries/create` | POST | Book entire itinerary (flights + hotel + activities) |
| `/itineraries/{id}` | GET | Get itinerary details |
| `/templates` | GET | Get trip style templates |

**Trip Styles**: romantic, adventure, cultural, foodie, budget

## Example API Calls

### Search Complete Trip Package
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

### Book Complete Itinerary
```bash
curl -X POST "http://localhost:8004/itineraries/create" \
  -H "Content-Type: application/json" \
  -d '{
    "traveler_name": "John Doe",
    "email": "john@example.com",
    "outbound_flight": {"flight_id": "FL001", "date": "2025-03-15", "passengers": 2},
    "return_flight": {"flight_id": "FL010", "date": "2025-03-18", "passengers": 2},
    "hotel": {"hotel_id": "HTL001", "room_type": "Standard Double", "check_in": "2025-03-15", "check_out": "2025-03-18", "guests": 2},
    "activities": [{"activity_id": "ACT001", "date": "2025-03-16", "time": "09:00", "participants": 2}]
  }'
```

### Individual Service Calls
```bash
# Search flights
curl "http://localhost:8001/flights/search?origin=JFK&destination=CDG&date=2025-03-15&passengers=2"

# Search hotels
curl "http://localhost:8002/hotels/search?city=Paris&check_in=2025-03-15&check_out=2025-03-18&guests=2"

# Search activities
curl "http://localhost:8003/activities/search?city=Paris&date=2025-03-16&category=Art&participants=2"
```

## Project Structure

```
DemoMCP/
├── README.md                    # This file
├── requirements.txt             # Python dependencies
├── run_all.py                   # Start all 4 services
│
├── flight_service/
│   ├── main.py                  # FastAPI app with rich OpenAPI
│   └── data.py                  # Mock flights, airlines, airports
│
├── hotel_service/
│   ├── main.py                  # FastAPI app with rich OpenAPI
│   └── data.py                  # Mock hotels and rooms
│
├── activity_service/
│   ├── main.py                  # FastAPI app with rich OpenAPI
│   └── data.py                  # Mock activities and tours
│
├── itinerary_service/
│   ├── main.py                  # Orchestration service
│   └── data.py                  # Trip templates
│
└── docs/
    ├── ARCHITECTURE.md          # System design documentation
    ├── MCP_INTEGRATION.md       # MCP gateway integration guide
    ├── FLIGHT_SERVICE.md        # Flight API documentation
    ├── HOTEL_SERVICE.md         # Hotel API documentation
    ├── ACTIVITY_SERVICE.md      # Activity API documentation
    └── ITINERARY_SERVICE.md     # Itinerary API documentation
```

## MCP Gateway Integration

The OpenAPI specs are designed for MCP gateway integration with:
- Rich descriptions for each endpoint
- Examples for all parameters
- Detailed response schemas
- Error documentation

See [docs/MCP_INTEGRATION.md](docs/MCP_INTEGRATION.md) for:
- Suggested MCP tool definitions
- Parameter mappings
- Agent workflow examples

## Mock Data

| Service | Data |
|---------|------|
| Flights | 11 routes, 6 airlines, 7 airports |
| Hotels | 8 properties, 2-5 stars, multiple room types |
| Activities | 14 experiences across 5 cities |

## Development

Each service supports hot-reload:

```bash
# Run single service
cd flight_service
uvicorn main:app --reload --port 8001

# Or run all services
python run_all.py
```

## Tech Stack

- **Python 3.11+**
- **FastAPI** - Modern web framework
- **Pydantic** - Data validation
- **Uvicorn** - ASGI server
- **httpx** - Async HTTP client (for Itinerary service)

## License

MIT License - Use freely for demos and learning.
