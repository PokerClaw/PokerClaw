"""
Pokerclaw Hand Evaluator 🃏
Evaluates poker hand strength.
"""

from typing import List, Dict, Tuple, Optional
from collections import Counter


class Card:
    """Represents a playing card."""
    
    RANKS = '23456789TJQKA'
    SUITS = 'cdhs'
    SUIT_SYMBOLS = {'c': '♣', 'd': '♦', 'h': '♥', 's': '♠'}
    
    def __init__(self, card_str: str):
        card_str = card_str.strip().upper()
        if len(card_str) == 2:
            self.rank = card_str[0].upper()
            self.suit = card_str[1].lower()
        else:
            raise ValueError(f"Invalid card: {card_str}")
        
        if self.rank not in self.RANKS or self.suit not in self.SUITS:
            raise ValueError(f"Invalid card: {card_str}")
        
        self.rank_value = self.RANKS.index(self.rank)
    
    def __str__(self):
        return f"{self.rank}{self.SUIT_SYMBOLS.get(self.suit, self.suit)}"
    
    def __repr__(self):
        return f"Card('{self.rank}{self.suit}')"
    
    def __eq__(self, other):
        return self.rank == other.rank and self.suit == other.suit
    
    def __hash__(self):
        return hash((self.rank, self.suit))


class Hand:
    """Represents a poker hand (hole cards)."""
    
    def __init__(self, hand_str: str):
        """
        Parse hand string like 'AhKh', 'AKs', 'AKo', 'AA'.
        """
        hand_str = hand_str.strip().replace(" ", "")
        
        if len(hand_str) == 4:
            # Full notation: AhKh
            self.card1 = Card(hand_str[:2])
            self.card2 = Card(hand_str[2:])
        elif len(hand_str) == 3:
            # Shorthand: AKs or AKo
            rank1, rank2, suited = hand_str[0], hand_str[1], hand_str[2].lower()
            if suited == 's':
                self.card1 = Card(f"{rank1}h")
                self.card2 = Card(f"{rank2}h")
            else:
                self.card1 = Card(f"{rank1}h")
                self.card2 = Card(f"{rank2}s")
        elif len(hand_str) == 2:
            # Pair or unpaired: AA or AK
            rank1, rank2 = hand_str[0], hand_str[1]
            if rank1 == rank2:
                self.card1 = Card(f"{rank1}h")
                self.card2 = Card(f"{rank2}s")
            else:
                self.card1 = Card(f"{rank1}h")
                self.card2 = Card(f"{rank2}s")
        else:
            raise ValueError(f"Invalid hand: {hand_str}")
        
        self.cards = [self.card1, self.card2]
    
    def __str__(self):
        return f"{self.card1}{self.card2}"
    
    def is_suited(self) -> bool:
        return self.card1.suit == self.card2.suit
    
    def is_pair(self) -> bool:
        return self.card1.rank == self.card2.rank
    
    def is_connector(self) -> bool:
        diff = abs(self.card1.rank_value - self.card2.rank_value)
        return diff == 1
    
    def high_card(self) -> Card:
        return self.card1 if self.card1.rank_value >= self.card2.rank_value else self.card2


class HandEvaluator:
    """Evaluates 5-7 card poker hands."""
    
    HAND_RANKS = [
        "High Card",
        "One Pair",
        "Two Pair",
        "Three of a Kind",
        "Straight",
        "Flush",
        "Full House",
        "Four of a Kind",
        "Straight Flush",
        "Royal Flush"
    ]
    
    def __init__(self):
        pass
    
    def evaluate(self, hole_cards: Hand, board: List[str]) -> Dict:
        """
        Evaluate a poker hand.
        
        Args:
            hole_cards: Player's hole cards
            board: Community cards (list of card strings)
            
        Returns:
            Dict with rank, strength, and description
        """
        # Combine hole cards and board
        all_cards = hole_cards.cards + [Card(c) for c in board]
        
        if len(all_cards) < 5:
            return {
                "rank": "Incomplete",
                "strength": 0,
                "description": f"Need {5 - len(all_cards)} more cards"
            }
        
        # Find best 5-card hand from available cards
        best_hand = self._find_best_hand(all_cards)
        
        return best_hand
    
    def _find_best_hand(self, cards: List[Card]) -> Dict:
        """Find the best 5-card hand from available cards."""
        from itertools import combinations
        
        best = {"rank": "High Card", "strength": 0, "cards": []}
        
        for combo in combinations(cards, 5):
            result = self._evaluate_five(list(combo))
            if result["strength"] > best["strength"]:
                best = result
        
        return best
    
    def _evaluate_five(self, cards: List[Card]) -> Dict:
        """Evaluate exactly 5 cards."""
        ranks = [c.rank_value for c in cards]
        suits = [c.suit for c in cards]
        
        rank_counts = Counter(ranks)
        is_flush = len(set(suits)) == 1
        
        # Check for straight
        sorted_ranks = sorted(set(ranks))
        is_straight = False
        straight_high = 0
        
        # Regular straight
        if len(sorted_ranks) == 5:
            if sorted_ranks[-1] - sorted_ranks[0] == 4:
                is_straight = True
                straight_high = sorted_ranks[-1]
        
        # Wheel (A-2-3-4-5)
        if sorted_ranks == [0, 1, 2, 3, 12]:
            is_straight = True
            straight_high = 3  # 5 high
        
        # Determine hand rank
        counts = sorted(rank_counts.values(), reverse=True)
        
        if is_straight and is_flush:
            if straight_high == 12:  # Ace high
                return {"rank": "Royal Flush", "strength": 900 + straight_high, "cards": cards}
            return {"rank": "Straight Flush", "strength": 800 + straight_high, "cards": cards}
        
        if counts == [4, 1]:
            quad_rank = [r for r, c in rank_counts.items() if c == 4][0]
            return {"rank": "Four of a Kind", "strength": 700 + quad_rank, "cards": cards}
        
        if counts == [3, 2]:
            trip_rank = [r for r, c in rank_counts.items() if c == 3][0]
            return {"rank": "Full House", "strength": 600 + trip_rank, "cards": cards}
        
        if is_flush:
            return {"rank": "Flush", "strength": 500 + max(ranks), "cards": cards}
        
        if is_straight:
            return {"rank": "Straight", "strength": 400 + straight_high, "cards": cards}
        
        if counts == [3, 1, 1]:
            trip_rank = [r for r, c in rank_counts.items() if c == 3][0]
            return {"rank": "Three of a Kind", "strength": 300 + trip_rank, "cards": cards}
        
        if counts == [2, 2, 1]:
            pairs = sorted([r for r, c in rank_counts.items() if c == 2], reverse=True)
            return {"rank": "Two Pair", "strength": 200 + pairs[0] * 14 + pairs[1], "cards": cards}
        
        if counts == [2, 1, 1, 1]:
            pair_rank = [r for r, c in rank_counts.items() if c == 2][0]
            return {"rank": "One Pair", "strength": 100 + pair_rank, "cards": cards}
        
        return {"rank": "High Card", "strength": max(ranks), "cards": cards}
    
    def get_outs(self, hole_cards: Hand, board: List[str], target: str = "any") -> Dict:
        """
        Calculate outs to improve.
        
        Args:
            hole_cards: Player's hole cards
            board: Current board
            target: What we're drawing to ('flush', 'straight', 'pair', 'any')
            
        Returns:
            Dict with outs count and cards
        """
        all_cards = hole_cards.cards + [Card(c) for c in board]
        suits = [c.suit for c in all_cards]
        ranks = [c.rank_value for c in all_cards]
        
        outs = []
        
        # Flush draw
        suit_counts = Counter(suits)
        for suit, count in suit_counts.items():
            if count == 4:
                # 9 outs to flush
                for rank in Card.RANKS:
                    card = Card(f"{rank}{suit}")
                    if card not in all_cards:
                        outs.append({"card": str(card), "makes": "Flush"})
        
        # Straight draw (simplified)
        sorted_ranks = sorted(set(ranks))
        # Open-ended: 8 outs
        # Gutshot: 4 outs
        
        # Overcard outs
        board_cards = [Card(c) for c in board]
        if board_cards:
            board_high = max(c.rank_value for c in board_cards)
            for card in hole_cards.cards:
                if card.rank_value > board_high:
                    for suit in Card.SUITS:
                        new_card = Card(f"{card.rank}{suit}")
                        if new_card not in all_cards:
                            outs.append({"card": str(new_card), "makes": "Top Pair"})
        
        return {
            "outs": len(outs),
            "cards": outs[:20],  # Limit output
            "equity_per_out": 2.2  # Rough approximation
        }
