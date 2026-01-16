"""Mock data and storage for the Itinerary Service."""

# In-memory itinerary storage
itineraries = {}

# Sample itinerary templates for AI suggestions
ITINERARY_TEMPLATES = {
    "romantic": {
        "name": "Romantic Getaway",
        "description": "Perfect for couples seeking romance and fine dining",
        "recommended_activities": ["Food", "Art"],
        "hotel_min_stars": 4,
    },
    "adventure": {
        "name": "Adventure Seeker",
        "description": "For thrill-seekers and outdoor enthusiasts",
        "recommended_activities": ["Adventure"],
        "hotel_min_stars": 3,
    },
    "cultural": {
        "name": "Cultural Explorer",
        "description": "Immerse yourself in local history and art",
        "recommended_activities": ["Culture", "Art"],
        "hotel_min_stars": 3,
    },
    "foodie": {
        "name": "Culinary Journey",
        "description": "Taste your way through the destination",
        "recommended_activities": ["Food"],
        "hotel_min_stars": 4,
    },
    "budget": {
        "name": "Budget Explorer",
        "description": "See more while spending less",
        "recommended_activities": ["Culture"],
        "hotel_min_stars": 2,
    },
}
