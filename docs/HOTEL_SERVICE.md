# Hotel Service API

Search and book hotels worldwide.

**Base URL:** `http://localhost:8002`

## Endpoints

### GET /hotels/search

Search for available hotels in a city.

**Parameters:**
| Name | Type | Required | Description |
|------|------|----------|-------------|
| city | string | Yes | City name (e.g., Paris, London, Tokyo) |
| check_in | string | Yes | Check-in date (YYYY-MM-DD) |
| check_out | string | Yes | Check-out date (YYYY-MM-DD) |
| guests | int | No | Number of guests (1-10, default: 1) |
| min_stars | int | No | Minimum star rating (1-5) |
| max_price | int | No | Maximum price per night |

**Example Request:**
```bash
curl "http://localhost:8002/hotels/search?city=Paris&check_in=2025-03-15&check_out=2025-03-18&guests=2"
```

**Example Response:**
```json
[
  {
    "id": "HTL002",
    "name": "Grand Hotel Opera",
    "city": "Paris",
    "address": "2 Rue Scribe, 75009 Paris",
    "star_rating": 5,
    "description": "Luxurious 5-star hotel near Opera Garnier...",
    "amenities": ["Free WiFi", "Spa", "Fitness center", "Restaurant"],
    "rating": 4.8,
    "reviews_count": 2891,
    "rooms": [
      {
        "type": "Superior Room",
        "price_per_night": 350,
        "total_price": 1050,
        "max_guests": 2,
        "available": 8
      }
    ],
    "check_in": "2025-03-15",
    "check_out": "2025-03-18",
    "nights": 3
  }
]
```

---

### GET /hotels/{hotel_id}

Get detailed information about a specific hotel.

**Example Request:**
```bash
curl "http://localhost:8002/hotels/HTL001"
```

**Example Response:**
```json
{
  "id": "HTL001",
  "name": "Le Marais Boutique Hotel",
  "city": "Paris",
  "address": "25 Rue de Rivoli, 75004 Paris",
  "star_rating": 4,
  "description": "Charming boutique hotel in the heart of Le Marais district...",
  "amenities": ["Free WiFi", "Breakfast included", "Air conditioning"],
  "rooms": [
    {"type": "Standard Double", "price_per_night": 180, "max_guests": 2, "available": 5},
    {"type": "Deluxe Double", "price_per_night": 250, "max_guests": 2, "available": 3},
    {"type": "Suite", "price_per_night": 400, "max_guests": 4, "available": 2}
  ],
  "rating": 4.6,
  "reviews_count": 1247
}
```

---

### POST /hotels/book

Book a hotel room.

**Request Body:**
```json
{
  "hotel_id": "HTL001",
  "room_type": "Standard Double",
  "check_in": "2025-03-15",
  "check_out": "2025-03-18",
  "guests": 2,
  "guest_name": "John Doe",
  "email": "john@example.com",
  "special_requests": "Late check-in requested"
}
```

**Example Request:**
```bash
curl -X POST "http://localhost:8002/hotels/book" \
  -H "Content-Type: application/json" \
  -d '{
    "hotel_id": "HTL001",
    "room_type": "Standard Double",
    "check_in": "2025-03-15",
    "check_out": "2025-03-18",
    "guests": 2,
    "guest_name": "John Doe",
    "email": "john@example.com"
  }'
```

**Example Response:**
```json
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
  "email": "john@example.com",
  "confirmation_code": "HCONF-X1Y2Z3"
}
```

---

### GET /bookings/{booking_id}

Retrieve details of an existing hotel booking.

---

### GET /cities

List all cities with available hotels.

**Example Response:**
```json
{
  "cities": ["Barcelona", "London", "Paris", "Rome", "Tokyo"]
}
```

## Available Hotels

### Paris
| Hotel | Stars | Price Range |
|-------|-------|-------------|
| Le Marais Boutique Hotel | 4 | $180 - $400/night |
| Grand Hotel Opera | 5 | $350 - $1500/night |
| Paris Budget Inn | 2 | $65 - $90/night |

### London
| Hotel | Stars | Price Range |
|-------|-------|-------------|
| Thames View Hotel | 4 | $195 - $420/night |
| Covent Garden Suites | 4 | $220 - $480/night |

### Tokyo
| Hotel | Stars | Price Range |
|-------|-------|-------------|
| Shinjuku Grand Hotel | 4 | $120 - $200/night |

### Rome
| Hotel | Stars | Price Range |
|-------|-------|-------------|
| Hotel Roma Antica | 4 | $165 - $380/night |

### Barcelona
| Hotel | Stars | Price Range |
|-------|-------|-------------|
| Barcelona Beach Resort | 4 | $140 - $320/night |

## Data Model

### Hotel
- **id**: Unique hotel identifier
- **name**: Hotel name
- **city**: City location
- **star_rating**: 1-5 stars
- **amenities**: List of amenities
- **rooms**: Available room types with pricing
- **rating**: Guest rating (1.0-5.0)
- **reviews_count**: Number of reviews

### Room
- **type**: Room type name
- **price_per_night**: Nightly rate
- **max_guests**: Maximum occupancy
- **available**: Rooms available

### Booking
- **booking_id**: Unique booking reference
- **confirmation_code**: Customer-facing code
- **nights**: Number of nights
- **total_price**: Total stay cost
