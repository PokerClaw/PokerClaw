"""
Pokerclaw Equity Calculator 🃏
Calculate hand vs hand and hand vs range equity.
"""

import random
from typing import List, Dict, Optional, Tuple
from .evaluator import Card, Hand, HandEvaluator


class EquityCalculator:
    """Calculate poker equity through Monte Carlo simulation."""
    
    def __init__(self, simulations: int = 10000):
        self.simulations = simulations
        self.evaluator = HandEvaluator()
    
    def hand_vs_hand(
        self,
        hand1: str,
        hand2: str,
        board: Optional[List[str]] = None
    ) -> Dict:
        """
        Calculate equity of hand1 vs hand2.
        
        Args:
            hand1: First hand (e.g., "AhKh")
            hand2: Second hand (e.g., "QsQc")
            board: Optional board cards
            
        Returns:
            Dict with equity percentages
        """
        h1 = Hand(hand1)
        h2 = Hand(hand2)
        board = board or []
        board_cards = [Card(c) for c in board]
        
        # Build deck without used cards
        used_cards = set(h1.cards + h2.cards + board_cards)
        deck = self._build_deck(exclude=used_cards)
        
        wins1 = 0
        wins2 = 0
        ties = 0
        
        cards_needed = 5 - len(board_cards)
        
        for _ in range(self.simulations):
            # Deal remaining board cards
            runout = random.sample(deck, cards_needed)
            full_board = [str(c) for c in board_cards + runout]
            
            # Evaluate both hands
            eval1 = self.evaluator.evaluate(h1, full_board)
            eval2 = self.evaluator.evaluate(h2, full_board)
            
            if eval1["strength"] > eval2["strength"]:
                wins1 += 1
            elif eval2["strength"] > eval1["strength"]:
                wins2 += 1
            else:
                ties += 1
        
        total = self.simulations
        return {
            "hand1": str(h1),
            "hand2": str(h2),
            "board": " ".join(board) if board else "Preflop",
            "equity1": (wins1 + ties/2) / total * 100,
            "equity2": (wins2 + ties/2) / total * 100,
            "win1": wins1 / total * 100,
            "win2": wins2 / total * 100,
            "tie": ties / total * 100
        }
    
    def hand_vs_range(
        self,
        hand: str,
        range_str: str,
        board: Optional[List[str]] = None
    ) -> Dict:
        """
        Calculate equity of hand vs a range of hands.
        
        Args:
            hand: Hero's hand
            range_str: Villain's range (e.g., "QQ+,AK")
            board: Optional board cards
            
        Returns:
            Dict with equity
        """
        h = Hand(hand)
        board = board or []
        board_cards = [Card(c) for c in board]
        
        # Parse range
        range_hands = self._parse_range(range_str)
        
        # Filter out hands that conflict with hero's cards or board
        blocked = set(h.cards + board_cards)
        valid_hands = []
        for rh in range_hands:
            try:
                rhand = Hand(rh)
                if not any(c in blocked for c in rhand.cards):
                    valid_hands.append(rhand)
            except:
                continue
        
        if not valid_hands:
            return {"error": "No valid hands in range"}
        
        total_equity = 0
        
        for villain_hand in valid_hands:
            result = self.hand_vs_hand(str(h), str(villain_hand), board)
            total_equity += result["equity1"]
        
        avg_equity = total_equity / len(valid_hands)
        
        return {
            "hand": str(h),
            "range": range_str,
            "board": " ".join(board) if board else "Preflop",
            "equity": avg_equity,
            "combos_in_range": len(valid_hands)
        }
    
    def calculate_from_text(self, query: str) -> Dict:
        """Parse text query and calculate equity."""
        query = query.lower().replace("versus", "vs")
        
        if " vs " not in query:
            return {"error": "Use format: AKs vs QQ"}
        
        parts = query.split(" vs ")
        hand1 = parts[0].strip().upper()
        
        rest = parts[1].strip()
        
        # Check for board
        board = None
        if " on " in rest:
            hand2, board_str = rest.split(" on ")
            hand2 = hand2.strip().upper()
            board = self._parse_board(board_str)
        else:
            hand2 = rest.upper()
        
        return self.hand_vs_hand(hand1, hand2, board)
    
    def _build_deck(self, exclude: set = None) -> List[Card]:
        """Build a deck excluding certain cards."""
        exclude = exclude or set()
        deck = []
        for rank in Card.RANKS:
            for suit in Card.SUITS:
                card = Card(f"{rank}{suit}")
                if card not in exclude:
                    deck.append(card)
        return deck
    
    def _parse_range(self, range_str: str) -> List[str]:
        """
        Parse a range string into list of hands.
        
        Examples:
            "QQ+" -> QQ, KK, AA
            "AK" -> AKs, AKo
            "AJs+" -> AJs, AQs, AKs
            "77-TT" -> 77, 88, 99, TT
        """
        hands = []
        range_str = range_str.upper().replace(" ", "")
        
        for part in range_str.split(","):
            part = part.strip()
            
            if "+" in part:
                # Premium+ notation
                base = part.replace("+", "")
                hands.extend(self._expand_plus(base))
            elif "-" in part:
                # Range notation
                hands.extend(self._expand_range(part))
            else:
                hands.extend(self._expand_hand(part))
        
        return hands
    
    def _expand_plus(self, base: str) -> List[str]:
        """Expand QQ+ or AJs+ notation."""
        hands = []
        ranks = Card.RANKS
        
        if len(base) == 2 and base[0] == base[1]:
            # Pair: QQ+
            start_idx = ranks.index(base[0])
            for i in range(start_idx, len(ranks)):
                hands.append(f"{ranks[i]}{ranks[i]}")
        elif len(base) == 3:
            # Suited/offsuit: AJs+
            high = base[0]
            suited = base[2].lower() == 's'
            high_idx = ranks.index(high)
            low_idx = ranks.index(base[1])
            
            for i in range(low_idx, high_idx):
                suffix = 's' if suited else 'o'
                hands.append(f"{high}{ranks[i]}{suffix}")
        
        return hands if hands else [base]
    
    def _expand_range(self, range_str: str) -> List[str]:
        """Expand 77-TT notation."""
        hands = []
        parts = range_str.split("-")
        if len(parts) != 2:
            return [range_str]
        
        start, end = parts
        ranks = Card.RANKS
        
        if len(start) == 2 and start[0] == start[1]:
            # Pair range
            start_idx = ranks.index(start[0])
            end_idx = ranks.index(end[0])
            for i in range(start_idx, end_idx + 1):
                hands.append(f"{ranks[i]}{ranks[i]}")
        
        return hands if hands else [range_str]
    
    def _expand_hand(self, hand: str) -> List[str]:
        """Expand a single hand notation."""
        if len(hand) == 2 and hand[0] != hand[1]:
            # AK -> AKs, AKo
            return [f"{hand}s", f"{hand}o"]
        return [hand]
    
    def _parse_board(self, board_str: str) -> List[str]:
        """Parse board string into list of cards."""
        board_str = board_str.strip().upper()
        # Handle formats: "QhJh2c" or "Qh Jh 2c"
        if " " in board_str:
            return board_str.split()
        else:
            # Split every 2 characters
            return [board_str[i:i+2] for i in range(0, len(board_str), 2)]
