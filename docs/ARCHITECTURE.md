# Architecture Overview

## System Design

This project demonstrates a microservices architecture for AI-powered travel planning. The system is designed to showcase how AI agents can orchestrate multiple services to complete complex tasks.

```
┌─────────────────────────────────────────────────────────────────────────┐
│                           USER / AI AGENT                                │
│                     (Claude, GPT, or other LLM)                         │
└─────────────────────────────────────────────────────────────────────────┘
                                    │
                                    │ Natural Language
                                    ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                            MCP GATEWAY                                   │
│                                                                          │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐    │
│  │search_flights│  │search_hotels│  │search_acts  │  │create_itin  │    │
│  │  MCP Tool   │  │  MCP Tool   │  │  MCP Tool   │  │  MCP Tool   │    │
│  └─────────────┘  └─────────────┘  └─────────────┘  └─────────────┘    │
│                                                                          │
│              Converts REST APIs ──► MCP Tool Definitions                 │
└─────────────────────────────────────────────────────────────────────────┘
                                    │
                                    │ REST/HTTP
                                    ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                          MICROSERVICES LAYER                             │
│                                                                          │
│  ┌──────────────────┐  ┌──────────────────┐  ┌──────────────────┐       │
│  │  FLIGHT SERVICE  │  │  HOTEL SERVICE   │  │ ACTIVITY SERVICE │       │
│  │    Port 8001     │  │    Port 8002     │  │    Port 8003     │       │
│  │                  │  │                  │  │                  │       │
│  │ • Search flights │  │ • Search hotels  │  │ • Search tours   │       │
│  │ • Get details    │  │ • Get details    │  │ • Get details    │       │
│  │ • Book flight    │  │ • Book room      │  │ • Book activity  │       │
│  │ • Get booking    │  │ • Get booking    │  │ • Get booking    │       │
│  └──────────────────┘  └──────────────────┘  └──────────────────┘       │
│                                                                          │
│  ┌──────────────────────────────────────────────────────────────────┐   │
│  │                     ITINERARY SERVICE                             │   │
│  │                        Port 8004                                  │   │
│  │                                                                   │   │
│  │  • Search complete trip packages (orchestrates all services)      │   │
│  │  • Create full itinerary (books flights + hotel + activities)     │   │
│  │  • Manage itineraries                                             │   │
│  │                                                                   │   │
│  │  Calls: Flight Service ◄──► Hotel Service ◄──► Activity Service   │   │
│  └──────────────────────────────────────────────────────────────────┘   │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                            DATA LAYER                                    │
│                    (In-memory mock data stores)                          │
│                                                                          │
│    Flights DB      Hotels DB       Activities DB      Itineraries DB    │
│    - Routes        - Properties    - Tours            - Trip records     │
│    - Bookings      - Rooms         - Experiences      - Booking refs     │
│                    - Bookings      - Bookings                            │
└─────────────────────────────────────────────────────────────────────────┘
```

## Service Responsibilities

### Flight Service (Port 8001)
**Domain:** Air travel
- Manages flight inventory and schedules
- Handles flight search with filtering
- Processes flight bookings
- Stores booking confirmations

### Hotel Service (Port 8002)
**Domain:** Accommodation
- Manages hotel inventory
- Handles room availability and pricing
- Processes hotel reservations
- Supports multiple room types per property

### Activity Service (Port 8003)
**Domain:** Tours & Experiences
- Manages activity catalog
- Handles availability by time slots
- Processes activity bookings
- Categorizes by experience type

### Itinerary Service (Port 8004)
**Domain:** Trip Orchestration
- **Key service for AI agents**
- Aggregates search across all services
- Creates bundled trip packages
- Handles multi-service transactions
- Provides trip style recommendations

## Data Flow

### Search Flow
```
User: "Find me a romantic trip to Paris"
           │
           ▼
    Itinerary Service
           │
    ┌──────┼──────┐
    ▼      ▼      ▼
 Flights Hotels Activities
    │      │      │
    └──────┼──────┘
           ▼
    Aggregated Results
    + Recommended Packages
```

### Booking Flow
```
User: "Book the budget package"
           │
           ▼
    Itinerary Service
           │
    ┌──────┼──────┐
    ▼      ▼      ▼
 Book    Book    Book
Flight  Hotel  Activity
    │      │      │
    └──────┼──────┘
           ▼
    Unified Itinerary
    (all confirmations)
```

## Technology Stack

| Component | Technology |
|-----------|------------|
| Language | Python 3.11+ |
| Framework | FastAPI |
| Server | Uvicorn |
| Validation | Pydantic |
| HTTP Client | httpx (async) |
| API Docs | OpenAPI 3.0 (Swagger) |

## Design Principles

### 1. Single Responsibility
Each service owns one domain and its data.

### 2. Loose Coupling
Services communicate only via REST APIs. No shared databases.

### 3. API-First
OpenAPI specifications define contracts. Auto-generated docs.

### 4. Stateless Services
No session state. All state in data stores.

### 5. Graceful Degradation
Itinerary service handles partial failures.

## AI Agent Integration

### Why This Architecture Works for Agents

1. **Clear Tool Boundaries**
   - Each endpoint = one tool
   - Clear inputs/outputs
   - Self-documenting via OpenAPI

2. **Composable Operations**
   - Search → Select → Book pattern
   - Agent can chain operations logically

3. **Rich Context**
   - Responses include all needed info
   - No hidden state to track

4. **Error Transparency**
   - Clear error messages
   - Partial success handling

### MCP Tool Mapping

| REST Endpoint | MCP Tool | Agent Use |
|---------------|----------|-----------|
| GET /flights/search | search_flights | Find flight options |
| GET /hotels/search | search_hotels | Find accommodation |
| GET /activities/search | search_activities | Find things to do |
| POST /itineraries/search-trip | search_trip | Find complete packages |
| POST /itineraries/create | create_itinerary | Book entire trip |

## Scaling Considerations

For production, consider:

1. **Database**: Replace in-memory with PostgreSQL/MongoDB
2. **Caching**: Add Redis for search results
3. **Queue**: Add message queue for booking processing
4. **Auth**: Add JWT authentication
5. **Rate Limiting**: Protect endpoints from abuse
6. **Monitoring**: Add logging, metrics, tracing
