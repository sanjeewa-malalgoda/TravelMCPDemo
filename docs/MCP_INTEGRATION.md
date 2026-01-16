# MCP Gateway Integration Guide

This guide explains how to integrate these REST APIs with an MCP (Model Context Protocol) gateway to enable AI agents to use them as tools.

## Overview

The MCP gateway acts as a bridge between AI agents and REST APIs:

```
AI Agent (Claude) ◄──MCP Protocol──► MCP Gateway ◄──REST──► Travel Services
```

## OpenAPI to MCP Mapping

Each service exposes an OpenAPI specification at `/openapi.json`. Your MCP gateway can use these to auto-generate tool definitions.

### Accessing OpenAPI Specs

```bash
# Flight Service
curl http://localhost:8001/openapi.json

# Hotel Service
curl http://localhost:8002/openapi.json

# Activity Service
curl http://localhost:8003/openapi.json

# Itinerary Service
curl http://localhost:8004/openapi.json
```

## Recommended MCP Tool Definitions

Below are suggested tool definitions for MCP. Adjust based on your gateway's requirements.

### Tool: search_flights

```json
{
  "name": "search_flights",
  "description": "Search for available flights between two airports. Returns flights with pricing for economy and business class, sorted by price. Use this when the user wants to find flight options for their trip.",
  "input_schema": {
    "type": "object",
    "properties": {
      "origin": {
        "type": "string",
        "description": "Origin airport code. Supported: JFK (New York), LAX (Los Angeles), CDG (Paris), LHR (London), NRT (Tokyo), FCO (Rome), BCN (Barcelona)"
      },
      "destination": {
        "type": "string",
        "description": "Destination airport code. Same codes as origin."
      },
      "date": {
        "type": "string",
        "description": "Travel date in YYYY-MM-DD format (e.g., 2025-03-15)"
      },
      "passengers": {
        "type": "integer",
        "description": "Number of passengers (1-9). Default: 1",
        "default": 1
      }
    },
    "required": ["origin", "destination", "date"]
  }
}
```

### Tool: search_hotels

```json
{
  "name": "search_hotels",
  "description": "Search for available hotels in a city. Returns hotels with room options, pricing, amenities, and ratings. Use this to find accommodation options for the user's trip.",
  "input_schema": {
    "type": "object",
    "properties": {
      "city": {
        "type": "string",
        "description": "City name. Supported: Paris, London, Tokyo, Rome, Barcelona"
      },
      "check_in": {
        "type": "string",
        "description": "Check-in date in YYYY-MM-DD format"
      },
      "check_out": {
        "type": "string",
        "description": "Check-out date in YYYY-MM-DD format"
      },
      "guests": {
        "type": "integer",
        "description": "Number of guests (1-10). Default: 1",
        "default": 1
      },
      "min_stars": {
        "type": "integer",
        "description": "Minimum star rating (1-5). Optional filter."
      },
      "max_price": {
        "type": "integer",
        "description": "Maximum price per night in USD. Optional filter."
      }
    },
    "required": ["city", "check_in", "check_out"]
  }
}
```

### Tool: search_activities

```json
{
  "name": "search_activities",
  "description": "Search for tours, activities, and experiences in a city. Returns activities with descriptions, pricing, available times, and what's included. Use this to find things to do at the destination.",
  "input_schema": {
    "type": "object",
    "properties": {
      "city": {
        "type": "string",
        "description": "City name. Supported: Paris, London, Tokyo, Rome, Barcelona"
      },
      "date": {
        "type": "string",
        "description": "Activity date in YYYY-MM-DD format"
      },
      "category": {
        "type": "string",
        "description": "Activity category filter. Options: Art (museums, galleries), Food (cooking classes, food tours), Culture (historical sites, walking tours), Adventure (outdoor activities)",
        "enum": ["Art", "Food", "Culture", "Adventure"]
      },
      "participants": {
        "type": "integer",
        "description": "Number of participants (1-20). Default: 1",
        "default": 1
      },
      "max_price": {
        "type": "integer",
        "description": "Maximum price per person in USD. Optional filter."
      }
    },
    "required": ["city", "date"]
  }
}
```

### Tool: search_trip_packages

```json
{
  "name": "search_trip_packages",
  "description": "Search for complete trip packages including flights, hotels, and activities. Returns curated package options within budget. This is the best tool for planning a complete trip - use it when the user describes their overall trip needs.",
  "input_schema": {
    "type": "object",
    "properties": {
      "origin": {
        "type": "string",
        "description": "Origin airport code (e.g., JFK, LAX)"
      },
      "destination": {
        "type": "string",
        "description": "Destination airport code (e.g., CDG for Paris, LHR for London)"
      },
      "departure_date": {
        "type": "string",
        "description": "Departure date in YYYY-MM-DD format"
      },
      "return_date": {
        "type": "string",
        "description": "Return date in YYYY-MM-DD format"
      },
      "travelers": {
        "type": "integer",
        "description": "Number of travelers"
      },
      "budget": {
        "type": "number",
        "description": "Maximum total budget in USD for the entire trip. Optional."
      },
      "trip_style": {
        "type": "string",
        "description": "Trip style preference that influences recommendations",
        "enum": ["romantic", "adventure", "cultural", "foodie", "budget"]
      }
    },
    "required": ["origin", "destination", "departure_date", "return_date", "travelers"]
  }
}
```

### Tool: book_flight

```json
{
  "name": "book_flight",
  "description": "Book a specific flight for passengers. Requires a flight_id from search results. Returns booking confirmation with confirmation code.",
  "input_schema": {
    "type": "object",
    "properties": {
      "flight_id": {
        "type": "string",
        "description": "Flight ID from search results (e.g., FL001)"
      },
      "date": {
        "type": "string",
        "description": "Travel date in YYYY-MM-DD format"
      },
      "passengers": {
        "type": "integer",
        "description": "Number of passengers"
      },
      "cabin_class": {
        "type": "string",
        "description": "Cabin class: economy or business",
        "enum": ["economy", "business"],
        "default": "economy"
      },
      "passenger_name": {
        "type": "string",
        "description": "Primary passenger's full name"
      },
      "email": {
        "type": "string",
        "description": "Contact email for booking confirmation"
      }
    },
    "required": ["flight_id", "date", "passengers", "passenger_name", "email"]
  }
}
```

### Tool: book_hotel

```json
{
  "name": "book_hotel",
  "description": "Book a hotel room. Requires hotel_id and room_type from search results. Returns booking confirmation.",
  "input_schema": {
    "type": "object",
    "properties": {
      "hotel_id": {
        "type": "string",
        "description": "Hotel ID from search results (e.g., HTL001)"
      },
      "room_type": {
        "type": "string",
        "description": "Room type name exactly as shown in search results (e.g., 'Standard Double', 'Deluxe Suite')"
      },
      "check_in": {
        "type": "string",
        "description": "Check-in date in YYYY-MM-DD format"
      },
      "check_out": {
        "type": "string",
        "description": "Check-out date in YYYY-MM-DD format"
      },
      "guests": {
        "type": "integer",
        "description": "Number of guests"
      },
      "guest_name": {
        "type": "string",
        "description": "Primary guest's full name"
      },
      "email": {
        "type": "string",
        "description": "Contact email for booking confirmation"
      },
      "special_requests": {
        "type": "string",
        "description": "Optional special requests (e.g., 'Late check-in', 'High floor')"
      }
    },
    "required": ["hotel_id", "room_type", "check_in", "check_out", "guests", "guest_name", "email"]
  }
}
```

### Tool: book_activity

```json
{
  "name": "book_activity",
  "description": "Book a tour or activity. Requires activity_id and time from search results. Returns booking confirmation with meeting point.",
  "input_schema": {
    "type": "object",
    "properties": {
      "activity_id": {
        "type": "string",
        "description": "Activity ID from search results (e.g., ACT001)"
      },
      "date": {
        "type": "string",
        "description": "Activity date in YYYY-MM-DD format"
      },
      "time": {
        "type": "string",
        "description": "Start time from available times in search results (e.g., '09:00', '14:00')"
      },
      "participants": {
        "type": "integer",
        "description": "Number of participants"
      },
      "participant_name": {
        "type": "string",
        "description": "Primary participant's full name"
      },
      "email": {
        "type": "string",
        "description": "Contact email for booking confirmation"
      },
      "phone": {
        "type": "string",
        "description": "Optional contact phone number"
      }
    },
    "required": ["activity_id", "date", "time", "participants", "participant_name", "email"]
  }
}
```

### Tool: create_itinerary

```json
{
  "name": "create_itinerary",
  "description": "Book a complete trip itinerary including flights, hotel, and activities in one transaction. Use this after search_trip_packages to book a selected package. Returns unified itinerary with all confirmation codes.",
  "input_schema": {
    "type": "object",
    "properties": {
      "traveler_name": {
        "type": "string",
        "description": "Traveler's full name"
      },
      "email": {
        "type": "string",
        "description": "Contact email"
      },
      "outbound_flight": {
        "type": "object",
        "description": "Outbound flight booking details",
        "properties": {
          "flight_id": {"type": "string"},
          "date": {"type": "string"},
          "passengers": {"type": "integer"},
          "cabin_class": {"type": "string", "enum": ["economy", "business"]}
        },
        "required": ["flight_id", "date", "passengers"]
      },
      "return_flight": {
        "type": "object",
        "description": "Return flight booking details (optional for one-way)",
        "properties": {
          "flight_id": {"type": "string"},
          "date": {"type": "string"},
          "passengers": {"type": "integer"},
          "cabin_class": {"type": "string", "enum": ["economy", "business"]}
        }
      },
      "hotel": {
        "type": "object",
        "description": "Hotel booking details",
        "properties": {
          "hotel_id": {"type": "string"},
          "room_type": {"type": "string"},
          "check_in": {"type": "string"},
          "check_out": {"type": "string"},
          "guests": {"type": "integer"}
        },
        "required": ["hotel_id", "room_type", "check_in", "check_out", "guests"]
      },
      "activities": {
        "type": "array",
        "description": "List of activities to book",
        "items": {
          "type": "object",
          "properties": {
            "activity_id": {"type": "string"},
            "date": {"type": "string"},
            "time": {"type": "string"},
            "participants": {"type": "integer"}
          },
          "required": ["activity_id", "date", "time", "participants"]
        }
      }
    },
    "required": ["traveler_name", "email", "outbound_flight", "hotel"]
  }
}
```

## Agent Conversation Example

Here's how an AI agent might use these tools:

```
User: "Plan a romantic 4-day trip to Paris for 2 people next month,
       budget around $3000. We love art and food."

Agent: I'll search for romantic trip packages to Paris.
[Calls: search_trip_packages]
  - origin: "JFK"
  - destination: "CDG"
  - departure_date: "2025-02-15"
  - return_date: "2025-02-19"
  - travelers: 2
  - budget: 3000
  - trip_style: "romantic"

[Results show Budget Friendly package at $2,150 and Premium at $4,200]

Agent: I found a great option within your budget! The Budget Friendly
       package includes:
       - Delta flight JFK→Paris (2 passengers): $1,040
       - Le Marais Boutique Hotel (3 nights): $540
       - Louvre Museum Tour: $130

       Total: $1,710 - well under budget!

       Want me to book this, or would you like different options?

User: "That looks good! Please book it. My name is John Smith,
       email john@example.com"

Agent: I'll book the complete itinerary for you.
[Calls: create_itinerary with all details]

Agent: Your romantic Paris trip is booked! Here are your confirmations:

       ✈️ Outbound Flight (Feb 15)
          Delta DL200, JFK → CDG
          Confirmation: CONF-ABC123

       ✈️ Return Flight (Feb 19)
          Air France AF002, CDG → JFK
          Confirmation: CONF-DEF456

       🏨 Hotel (Feb 15-19)
          Le Marais Boutique Hotel
          Standard Double Room
          Confirmation: HCONF-GHI789

       🎨 Activity (Feb 16)
          Louvre Museum Guided Tour, 9:00 AM
          Meet at: Louvre Pyramid, Main Entrance
          Confirmation: ACONF-JKL012

       Total: $1,710

       I've sent confirmations to john@example.com.
       Have an amazing trip!
```

## Error Handling

Your MCP gateway should handle these error cases:

| HTTP Code | Meaning | Agent Response |
|-----------|---------|----------------|
| 400 | Invalid request | Ask user to clarify input |
| 404 | Not found | Inform user and suggest alternatives |
| 500 | Server error | Apologize and suggest retry |

## Testing Your Integration

1. Start all services:
   ```bash
   python run_all.py
   ```

2. Verify OpenAPI specs are accessible:
   ```bash
   curl http://localhost:8001/openapi.json | jq '.info'
   ```

3. Test tool calls via your MCP gateway

4. Check Swagger UI for interactive testing:
   - http://localhost:8001/docs
   - http://localhost:8002/docs
   - http://localhost:8003/docs
   - http://localhost:8004/docs
