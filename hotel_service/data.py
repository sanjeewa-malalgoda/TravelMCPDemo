"""Mock hotel data for the Hotel Service."""

HOTELS = [
    # Paris Hotels
    {
        "id": "HTL001",
        "name": "Le Marais Boutique Hotel",
        "city": "Paris",
        "address": "25 Rue de Rivoli, 75004 Paris",
        "star_rating": 4,
        "description": "Charming boutique hotel in the heart of Le Marais district, walking distance to Notre-Dame and Centre Pompidou.",
        "amenities": ["Free WiFi", "Breakfast included", "Air conditioning", "24-hour front desk", "Concierge"],
        "rooms": [
            {"type": "Standard Double", "price_per_night": 180, "max_guests": 2, "available": 5},
            {"type": "Deluxe Double", "price_per_night": 250, "max_guests": 2, "available": 3},
            {"type": "Suite", "price_per_night": 400, "max_guests": 4, "available": 2},
        ],
        "rating": 4.6,
        "reviews_count": 1247,
    },
    {
        "id": "HTL002",
        "name": "Grand Hotel Opera",
        "city": "Paris",
        "address": "2 Rue Scribe, 75009 Paris",
        "star_rating": 5,
        "description": "Luxurious 5-star hotel near Opera Garnier with elegant rooms and world-class dining.",
        "amenities": ["Free WiFi", "Spa", "Fitness center", "Restaurant", "Bar", "Room service", "Valet parking"],
        "rooms": [
            {"type": "Superior Room", "price_per_night": 350, "max_guests": 2, "available": 8},
            {"type": "Deluxe Room", "price_per_night": 450, "max_guests": 2, "available": 6},
            {"type": "Executive Suite", "price_per_night": 750, "max_guests": 3, "available": 4},
            {"type": "Presidential Suite", "price_per_night": 1500, "max_guests": 4, "available": 1},
        ],
        "rating": 4.8,
        "reviews_count": 2891,
    },
    {
        "id": "HTL003",
        "name": "Paris Budget Inn",
        "city": "Paris",
        "address": "45 Boulevard de Strasbourg, 75010 Paris",
        "star_rating": 2,
        "description": "Affordable accommodation near Gare du Nord, perfect for budget travelers.",
        "amenities": ["Free WiFi", "24-hour front desk"],
        "rooms": [
            {"type": "Single Room", "price_per_night": 65, "max_guests": 1, "available": 10},
            {"type": "Double Room", "price_per_night": 85, "max_guests": 2, "available": 8},
            {"type": "Twin Room", "price_per_night": 90, "max_guests": 2, "available": 6},
        ],
        "rating": 3.9,
        "reviews_count": 892,
    },
    # London Hotels
    {
        "id": "HTL004",
        "name": "Thames View Hotel",
        "city": "London",
        "address": "100 Westminster Bridge Rd, London SE1 7UT",
        "star_rating": 4,
        "description": "Modern hotel with stunning views of the Thames and Big Ben, steps from Westminster.",
        "amenities": ["Free WiFi", "Restaurant", "Bar", "Fitness center", "Business center"],
        "rooms": [
            {"type": "City View Room", "price_per_night": 195, "max_guests": 2, "available": 7},
            {"type": "River View Room", "price_per_night": 280, "max_guests": 2, "available": 5},
            {"type": "Junior Suite", "price_per_night": 420, "max_guests": 3, "available": 3},
        ],
        "rating": 4.5,
        "reviews_count": 1653,
    },
    {
        "id": "HTL005",
        "name": "Covent Garden Suites",
        "city": "London",
        "address": "15 Henrietta St, London WC2E 8QH",
        "star_rating": 4,
        "description": "Stylish all-suite hotel in vibrant Covent Garden, ideal for theater lovers.",
        "amenities": ["Free WiFi", "Kitchenette", "Living area", "Daily housekeeping", "Concierge"],
        "rooms": [
            {"type": "Studio Suite", "price_per_night": 220, "max_guests": 2, "available": 6},
            {"type": "One-Bedroom Suite", "price_per_night": 320, "max_guests": 3, "available": 4},
            {"type": "Two-Bedroom Suite", "price_per_night": 480, "max_guests": 5, "available": 2},
        ],
        "rating": 4.7,
        "reviews_count": 987,
    },
    # Tokyo Hotels
    {
        "id": "HTL006",
        "name": "Shinjuku Grand Hotel",
        "city": "Tokyo",
        "address": "3-2-9 Nishi-Shinjuku, Shinjuku-ku, Tokyo",
        "star_rating": 4,
        "description": "Contemporary hotel in bustling Shinjuku with easy access to JR Station.",
        "amenities": ["Free WiFi", "Restaurant", "Convenience store", "Laundry", "Luggage storage"],
        "rooms": [
            {"type": "Standard Single", "price_per_night": 120, "max_guests": 1, "available": 12},
            {"type": "Standard Double", "price_per_night": 160, "max_guests": 2, "available": 10},
            {"type": "Superior Twin", "price_per_night": 200, "max_guests": 2, "available": 6},
        ],
        "rating": 4.4,
        "reviews_count": 2134,
    },
    # Rome Hotels
    {
        "id": "HTL007",
        "name": "Hotel Roma Antica",
        "city": "Rome",
        "address": "Via del Corso 126, 00186 Roma",
        "star_rating": 4,
        "description": "Elegant hotel in historic center, minutes from the Trevi Fountain and Spanish Steps.",
        "amenities": ["Free WiFi", "Breakfast terrace", "Bar", "Concierge", "Airport shuttle"],
        "rooms": [
            {"type": "Classic Room", "price_per_night": 165, "max_guests": 2, "available": 6},
            {"type": "Superior Room", "price_per_night": 220, "max_guests": 2, "available": 4},
            {"type": "Deluxe Suite", "price_per_night": 380, "max_guests": 3, "available": 2},
        ],
        "rating": 4.5,
        "reviews_count": 1456,
    },
    # Barcelona Hotels
    {
        "id": "HTL008",
        "name": "Barcelona Beach Resort",
        "city": "Barcelona",
        "address": "Passeig Maritim 42, 08003 Barcelona",
        "star_rating": 4,
        "description": "Beachfront hotel with Mediterranean views, close to Gothic Quarter.",
        "amenities": ["Free WiFi", "Pool", "Beach access", "Restaurant", "Bar", "Spa"],
        "rooms": [
            {"type": "Garden View Room", "price_per_night": 140, "max_guests": 2, "available": 8},
            {"type": "Sea View Room", "price_per_night": 195, "max_guests": 2, "available": 6},
            {"type": "Beach Suite", "price_per_night": 320, "max_guests": 4, "available": 3},
        ],
        "rating": 4.6,
        "reviews_count": 1823,
    },
]

# In-memory bookings storage
bookings = {}
