from typing import List, Dict

# In-memory database
DB: Dict[int, dict] = {
    1: {"id": 1, "method": "V60", "ratio": "1:16", "grind": "medium-fine", "rating": 5, "notes": "Sweet and bright"},
    2: {"id": 2, "method": "AeroPress", "ratio": "1:15", "grind": "medium", "rating": 4, "notes": "Clean body"}
}

NEXT_ID = 3