# Activity Service API

Search and book tours, activities, and experiences.

**Base URL:** `http://localhost:8003`

## Endpoints

### GET /activities/search

Search for available activities and tours in a city.

**Parameters:**
| Name | Type | Required | Description |
|------|------|----------|-------------|
| city | string | Yes | City name (e.g., Paris, London, Tokyo) |
| date | string | Yes | Activity date (YYYY-MM-DD) |
| category | string | No | Category filter (Art, Food, Culture, Adventure) |
| participants | int | No | Number of participants (1-20, default: 1) |
| max_price | int | No | Maximum price per person |

**Example Request:**
```bash
curl "http://localhost:8003/activities/search?city=Paris&date=2025-03-16&category=Food&participants=2"
```

**Example Response:**
```json
[
  {
    "id": "ACT003",
    "name": "French Cooking Class",
    "city": "Paris",
    "category": "Food",
    "description": "Learn to cook classic French dishes with a professional chef...",
    "duration_hours": 4.0,
    "price_per_person": 95,
    "available_slots": 6,
    "meeting_point": "Chef's Kitchen, Le Marais District",
    "includes": ["All ingredients", "Recipe booklet", "Wine pairing", "Meal you prepare"],
    "languages": ["English", "French"],
    "rating": 4.9,
    "reviews_count": 892,
    "times": ["10:00", "15:00"],
    "date": "2025-03-16",
    "total_price_for_group": 190
  }
]
```

---

### GET /activities/{activity_id}

Get detailed information about a specific activity.

**Example Request:**
```bash
curl "http://localhost:8003/activities/ACT001"
```

---

### POST /activities/book

Book an activity for specified participants.

**Request Body:**
```json
{
  "activity_id": "ACT001",
  "date": "2025-03-16",
  "time": "09:00",
  "participants": 2,
  "participant_name": "John Doe",
  "email": "john@example.com",
  "phone": "+1-555-123-4567"
}
```

**Example Request:**
```bash
curl -X POST "http://localhost:8003/activities/book" \
  -H "Content-Type: application/json" \
  -d '{
    "activity_id": "ACT001",
    "date": "2025-03-16",
    "time": "09:00",
    "participants": 2,
    "participant_name": "John Doe",
    "email": "john@example.com"
  }'
```

**Example Response:**
```json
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
  "email": "john@example.com",
  "confirmation_code": "ACONF-X1Y2Z3"
}
```

---

### GET /bookings/{booking_id}

Retrieve details of an existing activity booking.

---

### GET /categories

List all activity categories.

**Example Response:**
```json
{
  "categories": ["Art", "Food", "Culture", "Adventure"]
}
```

---

### GET /cities

List all cities with available activities.

## Available Activities by City

### Paris
| Activity | Category | Duration | Price |
|----------|----------|----------|-------|
| Louvre Museum Guided Tour | Art | 3 hours | $65/person |
| Seine River Dinner Cruise | Food | 2.5 hours | $120/person |
| French Cooking Class | Food | 4 hours | $95/person |
| Montmartre Walking Tour | Culture | 2.5 hours | $35/person |
| Eiffel Tower Summit Access | Adventure | 2 hours | $55/person |

### London
| Activity | Category | Duration | Price |
|----------|----------|----------|-------|
| Tower of London & Crown Jewels | Culture | 3 hours | $45/person |
| Harry Potter Studio Tour | Culture | 4 hours | $85/person |
| Traditional Pub Walking Tour | Food | 3 hours | $40/person |

### Tokyo
| Activity | Category | Duration | Price |
|----------|----------|----------|-------|
| Sushi Making Class | Food | 3 hours | $80/person |
| Tokyo Night Photography Tour | Art | 3 hours | $75/person |

### Rome
| Activity | Category | Duration | Price |
|----------|----------|----------|-------|
| Colosseum Underground Tour | Culture | 3 hours | $75/person |
| Pasta Making with Italian Grandma | Food | 4 hours | $85/person |

### Barcelona
| Activity | Category | Duration | Price |
|----------|----------|----------|-------|
| Sagrada Familia Guided Tour | Art | 2 hours | $55/person |
| Tapas & Wine Tasting Tour | Food | 3.5 hours | $70/person |

## Categories

| Category | Description |
|----------|-------------|
| **Art** | Museums, galleries, photography tours |
| **Food** | Cooking classes, food tours, dining experiences |
| **Culture** | Historical sites, walking tours, local experiences |
| **Adventure** | Outdoor activities, scenic viewpoints, active tours |

## Data Model

### Activity
- **id**: Unique activity identifier
- **name**: Activity name
- **city**: City location
- **category**: Art, Food, Culture, or Adventure
- **duration_hours**: Activity duration
- **price_per_person**: Per-person pricing
- **available_slots**: Remaining spots
- **meeting_point**: Where to meet
- **includes**: What's included
- **languages**: Available languages
- **times**: Available start times
- **rating**: Guest rating (1.0-5.0)

### Booking
- **booking_id**: Unique booking reference
- **confirmation_code**: Customer-facing code
- **total_price**: Total for all participants
- **meeting_point**: Where to go
