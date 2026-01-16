"""Mock flight data for the Flight Service."""

from datetime import datetime, timedelta

# Generate dates for the next 30 days
def get_future_date(days: int) -> str:
    return (datetime.now() + timedelta(days=days)).strftime("%Y-%m-%d")

AIRLINES = [
    {"code": "AA", "name": "American Airlines"},
    {"code": "UA", "name": "United Airlines"},
    {"code": "DL", "name": "Delta Airlines"},
    {"code": "AF", "name": "Air France"},
    {"code": "BA", "name": "British Airways"},
    {"code": "LH", "name": "Lufthansa"},
]

AIRPORTS = {
    "JFK": {"city": "New York", "name": "John F. Kennedy International"},
    "LAX": {"city": "Los Angeles", "name": "Los Angeles International"},
    "CDG": {"city": "Paris", "name": "Charles de Gaulle"},
    "LHR": {"city": "London", "name": "Heathrow"},
    "NRT": {"city": "Tokyo", "name": "Narita International"},
    "FCO": {"city": "Rome", "name": "Leonardo da Vinci"},
    "BCN": {"city": "Barcelona", "name": "Barcelona-El Prat"},
}

# Mock flight database
FLIGHTS = [
    # NYC to Paris
    {
        "id": "FL001",
        "airline": "AF",
        "flight_number": "AF001",
        "origin": "JFK",
        "destination": "CDG",
        "departure_time": "08:00",
        "arrival_time": "21:30",
        "duration_hours": 7.5,
        "price_economy": 650,
        "price_business": 2400,
        "available_seats": 45,
    },
    {
        "id": "FL002",
        "airline": "AA",
        "flight_number": "AA100",
        "origin": "JFK",
        "destination": "CDG",
        "departure_time": "17:30",
        "arrival_time": "07:00",
        "duration_hours": 7.5,
        "price_economy": 580,
        "price_business": 2100,
        "available_seats": 23,
    },
    {
        "id": "FL003",
        "airline": "DL",
        "flight_number": "DL200",
        "origin": "JFK",
        "destination": "CDG",
        "departure_time": "22:00",
        "arrival_time": "11:30",
        "duration_hours": 7.5,
        "price_economy": 520,
        "price_business": 1950,
        "available_seats": 67,
    },
    # NYC to London
    {
        "id": "FL004",
        "airline": "BA",
        "flight_number": "BA178",
        "origin": "JFK",
        "destination": "LHR",
        "departure_time": "19:00",
        "arrival_time": "07:00",
        "duration_hours": 7,
        "price_economy": 550,
        "price_business": 2200,
        "available_seats": 34,
    },
    {
        "id": "FL005",
        "airline": "AA",
        "flight_number": "AA106",
        "origin": "JFK",
        "destination": "LHR",
        "departure_time": "21:30",
        "arrival_time": "09:30",
        "duration_hours": 7,
        "price_economy": 480,
        "price_business": 1900,
        "available_seats": 52,
    },
    # NYC to Tokyo
    {
        "id": "FL006",
        "airline": "UA",
        "flight_number": "UA79",
        "origin": "JFK",
        "destination": "NRT",
        "departure_time": "11:00",
        "arrival_time": "14:30",
        "duration_hours": 14,
        "price_economy": 1200,
        "price_business": 5500,
        "available_seats": 28,
    },
    # LA to Paris
    {
        "id": "FL007",
        "airline": "AF",
        "flight_number": "AF065",
        "origin": "LAX",
        "destination": "CDG",
        "departure_time": "16:45",
        "arrival_time": "12:30",
        "duration_hours": 10.75,
        "price_economy": 720,
        "price_business": 2800,
        "available_seats": 41,
    },
    # Paris to Rome
    {
        "id": "FL008",
        "airline": "AF",
        "flight_number": "AF1104",
        "origin": "CDG",
        "destination": "FCO",
        "departure_time": "09:15",
        "arrival_time": "11:30",
        "duration_hours": 2.25,
        "price_economy": 120,
        "price_business": 350,
        "available_seats": 89,
    },
    # London to Barcelona
    {
        "id": "FL009",
        "airline": "BA",
        "flight_number": "BA478",
        "origin": "LHR",
        "destination": "BCN",
        "departure_time": "07:30",
        "arrival_time": "10:45",
        "duration_hours": 2.25,
        "price_economy": 95,
        "price_business": 280,
        "available_seats": 76,
    },
    # Return flights
    {
        "id": "FL010",
        "airline": "AF",
        "flight_number": "AF002",
        "origin": "CDG",
        "destination": "JFK",
        "departure_time": "10:30",
        "arrival_time": "13:00",
        "duration_hours": 8.5,
        "price_economy": 680,
        "price_business": 2500,
        "available_seats": 38,
    },
    {
        "id": "FL011",
        "airline": "BA",
        "flight_number": "BA179",
        "origin": "LHR",
        "destination": "JFK",
        "departure_time": "09:00",
        "arrival_time": "12:00",
        "duration_hours": 8,
        "price_economy": 590,
        "price_business": 2300,
        "available_seats": 44,
    },
]

# In-memory bookings storage
bookings = {}
