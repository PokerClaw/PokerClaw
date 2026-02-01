"""
Pokerclaw Hand Analyzer 🃏
Full hand analysis with recommendations.
"""

import re
from typing import Dict, List, Optional, Any

from ..game.evaluator import Hand, HandEvaluator, Card
from ..game.equity import EquityCalculator
from ..utils.logger import Logger

logger = Logger("analyzer")


class HandAnalyzer:
    """Analyzes poker hands and provides recommendations."""
    
    def __init__(self):
        self.evaluator = HandEvaluator()
        self.equity_calc = EquityCalculator(simulations=5000)
        self.is_ready = False
    
    async def initialize(self):
        """Initialize analyzer."""
        self.is_ready = True
        logger.info("Hand analyzer initialized")
    
    async def analyze(
        self,
        hand: str,
        board: Optional[List[str]] = None,
        position: str = "BTN",
        stack_size: int = 100,
        pot_size: int = 0,
        villain_action: str = "",
        villain_profile: str = "unknown"
    ) -> Dict[str, Any]:
        """
        Analyze a hand situation.
        
        Args:
            hand: Hero's hand (e.g., "AhKh")
            board: Board cards
            position: Hero's position
            stack_size: Stack in big blinds
            pot_size: Current pot in big blinds
            villain_action: What villain did
            villain_profile: TAG, LAG, NIT, unknown
            
        Returns:
            Complete analysis
        """
        h = Hand(hand)
        board = board or []
        
        analysis = {
            "hand": str(h),
            "board": " ".join(board) if board else "Preflop",
            "position": position,
            "stack": f"{stack_size}bb",
            "pot": f"{pot_size}bb" if pot_size else "N/A"
        }
        
        # Evaluate current hand
        if board:
            eval_result = self.evaluator.evaluate(h, board)
            analysis["made_hand"] = eval_result["rank"]
            analysis["hand_strength"] = eval_result["strength"]
        else:
            analysis["made_hand"] = "Preflop"
            analysis["hand_strength"] = self._preflop_strength(h)
        
        # Find draws
        if board and len(board) < 5:
            analysis["draws"] = self._find_draws(h, board)
            analysis["outs"] = self._count_outs(h, board)
        
        # Estimate equity
        if board:
            # Simplified equity vs typical range
            analysis["equity"] = self._estimate_equity(h, board, villain_profile)
        else:
            analysis["equity"] = self._preflop_equity(h)
        
        # Generate recommendation
        recommendation = self._get_recommendation(
            h, board, position, stack_size, pot_size, 
            villain_action, villain_profile, analysis
        )
        analysis["recommendation"] = recommendation["action"]
        analysis["reasoning"] = recommendation["reasoning"]
        
        if recommendation.get("sizing"):
            analysis["sizing"] = recommendation["sizing"]
        
        return analysis
    
    async def analyze_from_text(self, query: str) -> Dict[str, Any]:
        """Parse text query and analyze."""
        query = query.lower()
        
        # Extract hand
        hand_match = re.search(r'([akqjt2-9]{1,2}[shcd]?[akqjt2-9]?[shcd]?)', query, re.I)
        hand = hand_match.group(1).upper() if hand_match else "AsKs"
        
        # Extract board
        board = []
        if " on " in query:
            board_part = query.split(" on ")[1].split()[0:3]
            board = [c.upper() for c in board_part if len(c) == 2]
        
        # Extract position
        position = "BTN"
        for pos in ["UTG", "MP", "CO", "BTN", "SB", "BB", "HJ"]:
            if pos.lower() in query:
                position = pos
                break
        
        # Extract villain action
        villain_action = ""
        if "bet" in query:
            villain_action = "bet"
        elif "raise" in query:
            villain_action = "raise"
        elif "check" in query:
            villain_action = "check"
        
        # Extract sizing
        pot_size = 10  # default
        size_match = re.search(r'(\d+)%', query)
        if size_match:
            villain_action += f" {size_match.group(1)}% pot"
        
        return await self.analyze(
            hand=hand,
            board=board,
            position=position,
            pot_size=pot_size,
            villain_action=villain_action
        )
    
    def _preflop_strength(self, hand: Hand) -> int:
        """Get preflop hand strength (0-100)."""
        # Simplified hand rankings
        premium = ["AA", "KK", "QQ", "AKS", "AKO"]
        strong = ["JJ", "TT", "AQS", "AQO", "AJS", "KQS"]
        medium = ["99", "88", "ATS", "AJO", "KJS", "QJS", "KQO"]
        
        hand_str = f"{hand.card1.rank}{hand.card2.rank}"
        if hand.is_pair():
            hand_str = f"{hand.card1.rank}{hand.card1.rank}"
        
        suited = "S" if hand.is_suited() else "O"
        full_hand = hand_str + suited if not hand.is_pair() else hand_str
        
        if hand_str in ["AA", "KK"]:
            return 95
        elif hand_str in ["QQ", "JJ"] or full_hand == "AKS":
            return 85
        elif hand_str in ["TT", "99"] or "AK" in full_hand:
            return 75
        elif hand.is_pair():
            return 60
        elif hand.high_card().rank in "AK":
            return 55
        else:
            return 40
    
    def _preflop_equity(self, hand: Hand) -> int:
        """Estimate preflop equity."""
        return self._preflop_strength(hand) - 5
    
    def _find_draws(self, hand: Hand, board: List[str]) -> List[str]:
        """Find available draws."""
        draws = []
        all_cards = hand.cards + [Card(c) for c in board]
        
        suits = [c.suit for c in all_cards]
        ranks = [c.rank_value for c in all_cards]
        
        # Flush draw
        from collections import Counter
        suit_counts = Counter(suits)
        for suit, count in suit_counts.items():
            if count == 4:
                draws.append("Flush draw (9 outs)")
        
        # Straight draw (simplified)
        sorted_ranks = sorted(set(ranks))
        
        # Check for 4 in a row (OESD)
        for i in range(len(sorted_ranks) - 3):
            if sorted_ranks[i+3] - sorted_ranks[i] == 3:
                draws.append("OESD (8 outs)")
                break
        
        # Gutshot
        gaps = []
        for i in range(len(sorted_ranks) - 1):
            if sorted_ranks[i+1] - sorted_ranks[i] == 2:
                gaps.append(sorted_ranks[i] + 1)
        if gaps and "OESD" not in str(draws):
            draws.append("Gutshot (4 outs)")
        
        # Overcards
        if board:
            board_high = max(Card(c).rank_value for c in board)
            overcards = sum(1 for c in hand.cards if c.rank_value > board_high)
            if overcards > 0:
                draws.append(f"{overcards} overcard(s) ({overcards * 3} outs)")
        
        return draws
    
    def _count_outs(self, hand: Hand, board: List[str]) -> int:
        """Count total outs."""
        draws = self._find_draws(hand, board)
        outs = 0
        for draw in draws:
            if "9 outs" in draw:
                outs += 9
            elif "8 outs" in draw:
                outs += 8
            elif "4 outs" in draw:
                outs += 4
            elif "overcard" in draw.lower():
                match = re.search(r'(\d+) outs', draw)
                if match:
                    outs += int(match.group(1))
        return min(outs, 21)  # Cap at reasonable max
    
    def _estimate_equity(self, hand: Hand, board: List[str], villain_profile: str) -> int:
        """Estimate equity vs villain's range."""
        # Simplified equity estimation based on hand strength and draws
        eval_result = self.evaluator.evaluate(hand, board)
        base_equity = 30
        
        # Add for made hands
        if eval_result["rank"] == "One Pair":
            base_equity = 50
        elif eval_result["rank"] == "Two Pair":
            base_equity = 65
        elif eval_result["rank"] == "Three of a Kind":
            base_equity = 75
        elif "Straight" in eval_result["rank"] or "Flush" in eval_result["rank"]:
            base_equity = 85
        elif eval_result["rank"] == "Full House":
            base_equity = 95
        
        # Add for draws
        outs = self._count_outs(hand, board)
        equity_from_draws = outs * 2  # ~2% per out
        
        return min(base_equity + equity_from_draws, 95)
    
    def _get_recommendation(
        self,
        hand: Hand,
        board: List[str],
        position: str,
        stack: int,
        pot: int,
        villain_action: str,
        villain_profile: str,
        analysis: Dict
    ) -> Dict:
        """Generate action recommendation."""
        equity = analysis.get("equity", 50)
        draws = analysis.get("draws", [])
        made_hand = analysis.get("made_hand", "")
        
        # Preflop
        if not board:
            strength = analysis.get("hand_strength", 50)
            if strength >= 85:
                return {
                    "action": "RAISE / 3-BET",
                    "reasoning": "Premium hand. Build the pot.",
                    "sizing": "3x-4x"
                }
            elif strength >= 65:
                return {
                    "action": "RAISE",
                    "reasoning": "Strong hand. Open or call.",
                    "sizing": "2.5x-3x"
                }
            elif strength >= 50 and position in ["BTN", "CO", "HJ"]:
                return {
                    "action": "RAISE (position dependent)",
                    "reasoning": "Playable in position.",
                    "sizing": "2.5x"
                }
            else:
                return {
                    "action": "FOLD",
                    "reasoning": "Not strong enough for this position."
                }
        
        # Postflop
        if equity >= 70:
            return {
                "action": "VALUE BET / RAISE",
                "reasoning": f"Strong hand ({made_hand}). Extract value.",
                "sizing": "66%-100% pot"
            }
        elif equity >= 50 or len(draws) >= 2:
            return {
                "action": "BET / CALL",
                "reasoning": f"Good equity ({equity}%) with {len(draws)} draw(s). Semi-bluff or call.",
                "sizing": "50%-75% pot"
            }
        elif draws and "bet" in villain_action.lower():
            pot_odds = 33  # Assume ~33% pot odds
            if equity > pot_odds:
                return {
                    "action": "CALL",
                    "reasoning": f"Getting odds to draw. Need {pot_odds}%, have {equity}%."
                }
            else:
                return {
                    "action": "FOLD",
                    "reasoning": f"Not enough equity to call. Need {pot_odds}%, have {equity}%."
                }
        else:
            return {
                "action": "CHECK / FOLD",
                "reasoning": "Weak hand, no draws. Give up or check for free card."
            }
