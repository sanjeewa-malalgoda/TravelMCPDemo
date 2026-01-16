# Flight Service API

Search and book flights between airports worldwide.

**Base URL:** `http://localhost:8001`

## Endpoints

### GET /flights/search

Search for available flights between two airports.

**Parameters:**
| Name | Type | Required | Description |
|------|------|----------|-------------|
| origin | string | Yes | Origin airport code (e.g., JFK, LAX) |
| destination | string | Yes | Destination airport code (e.g., CDG, LHR) |
| date | string | Yes | Travel date (YYYY-MM-DD) |
| passengers | int | No | Number of passengers (1-9, default: 1) |

**Example Request:**
```bash
curl "http://localhost:8001/flights/search?origin=JFK&destination=CDG&date=2025-03-15&passengers=2"
```

**Example Response:**
```json
[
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
    "available_seats": 45
  }
]
```

---

### GET /flights/{flight_id}

Get detailed information about a specific flight.

**Example Request:**
```bash
curl "http://localhost:8001/flights/FL001"
```

**Example Response:**
```json
{
  "id": "FL001",
  "airline": "AF",
  "airline_name": "Air France",
  "flight_number": "AF001",
  "origin": "JFK",
  "destination": "CDG",
  "departure_time": "08:00",
  "arrival_time": "21:30",
  "duration_hours": 7.5,
  "price_economy": 650,
  "price_business": 2400,
  "available_seats": 45,
  "origin_airport": {
    "city": "New York",
    "name": "John F. Kennedy International"
  },
  "destination_airport": {
    "city": "Paris",
    "name": "Charles de Gaulle"
  }
}
```

---

### POST /flights/book

Book a flight for specified passengers.

**Request Body:**
```json
{
  "flight_id": "FL001",
  "date": "2025-03-15",
  "passengers": 2,
  "cabin_class": "economy",
  "passenger_name": "John Doe",
  "email": "john@example.com"
}
```

**Example Request:**
```bash
curl -X POST "http://localhost:8001/flights/book" \
  -H "Content-Type: application/json" \
  -d '{
    "flight_id": "FL001",
    "date": "2025-03-15",
    "passengers": 2,
    "cabin_class": "economy",
    "passenger_name": "John Doe",
    "email": "john@example.com"
  }'
```

**Example Response:**
```json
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
  "email": "john@example.com",
  "confirmation_code": "CONF-X1Y2Z3"
}
```

---

### GET /bookings/{booking_id}

Retrieve details of an existing booking.

**Example Request:**
```bash
curl "http://localhost:8001/bookings/BK-A1B2C3D4"
```

---

### GET /airports

List all available airports.

**Example Response:**
```json
{
  "JFK": {"city": "New York", "name": "John F. Kennedy International"},
  "CDG": {"city": "Paris", "name": "Charles de Gaulle"},
  "LHR": {"city": "London", "name": "Heathrow"},
  "NRT": {"city": "Tokyo", "name": "Narita International"},
  "FCO": {"city": "Rome", "name": "Leonardo da Vinci"},
  "BCN": {"city": "Barcelona", "name": "Barcelona-El Prat"}
}
```

## Available Routes

| Origin | Destinations |
|--------|--------------|
| JFK (New York) | CDG (Paris), LHR (London), NRT (Tokyo) |
| LAX (Los Angeles) | CDG (Paris) |
| CDG (Paris) | JFK (New York), FCO (Rome) |
| LHR (London) | JFK (New York), BCN (Barcelona) |

## Data Model

### Flight
- **id**: Unique flight identifier
- **airline**: Airline code (AF, BA, AA, etc.)
- **flight_number**: Flight number
- **origin/destination**: Airport codes
- **departure_time/arrival_time**: Local times (HH:MM)
- **duration_hours**: Flight duration
- **price_economy/price_business**: Per-person pricing
- **available_seats**: Remaining seats

### Booking
- **booking_id**: Unique booking reference
- **confirmation_code**: Customer-facing code
- **status**: confirmed, cancelled
- **total_price**: Total for all passengers
