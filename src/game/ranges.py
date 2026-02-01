"""Pokerclaw Range Manager"""

from typing import Dict, Any


class RangeManager:
    """Manages poker hand ranges."""
    
    RANGES = {
        "UTG": {
            "open": "77+, AJs+, KQs, AQo+",
            "vpip": 12
        },
        "MP": {
            "open": "66+, ATs+, KJs+, QJs, AJo+, KQo",
            "vpip": 15
        },
        "CO": {
            "open": "55+, A8s+, K9s+, Q9s+, J9s+, T9s, A9o+, KTo+, QJo",
            "vpip": 22
        },
        "BTN": {
            "open": "22+, A2s+, K5s+, Q7s+, J8s+, T8s+, 97s+, 86s+, 75s+, 64s+, 54s, A7o+, K9o+, Q9o+, J9o+, T9o",
            "vpip": 35
        },
        "SB": {
            "open": "22+, A2s+, K7s+, Q9s+, J9s+, T8s+, 97s+, 86s+, A5o+, K9o+, QTo+, JTo",
            "vpip": 30
        }
    }
    
    def get_range_from_text(self, query: str) -> Dict[str, Any]:
        """Get range from text query."""
        query = query.upper()
        
        position = "BTN"
        for pos in self.RANGES.keys():
            if pos in query:
                position = pos
                break
        
        action = "open"
        if "3BET" in query or "3-BET" in query:
            action = "3bet"
        elif "CALL" in query:
            action = "call"
        
        range_data = self.RANGES.get(position, self.RANGES["BTN"])
        
        return {
            "position": position,
            "action": action,
            "range": range_data.get("open", "Unknown"),
            "hands_count": range_data.get("vpip", 20) * 6,  # Rough combo count
            "vpip": range_data.get("vpip", 20)
        }
