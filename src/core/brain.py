"""
Pokerclaw Brain - Core AI Logic 🃏
"""

import asyncio
from typing import Optional, Dict, List, Any

from .personality import Personality
from .strategy import StrategyEngine, BankrollManager
from ..game.evaluator import HandEvaluator
from ..game.equity import EquityCalculator
from ..game.ranges import RangeManager
from ..ai.analyzer import HandAnalyzer
from ..ai.gto import GTOSolver
from ..ai.icm import ICMCalculator
from ..utils.logger import Logger

logger = Logger("brain")


class PokerclawBrain:
    """Central intelligence of Pokerclaw."""
    
    def __init__(self, config, personality: Personality):
        self.config = config
        self.personality = personality
        self.evaluator = HandEvaluator()
        self.equity_calc = EquityCalculator()
        self.range_manager = RangeManager()
        self.analyzer = HandAnalyzer()
        self.gto = GTOSolver()
        self.icm = ICMCalculator()
        self.bankroll = BankrollManager()
        self.is_ready = False
    
    async def initialize(self):
        """Initialize all components."""
        logger.info("Initializing Pokerclaw brain...")
        await self.analyzer.initialize()
        await self.gto.initialize()
        self.is_ready = True
        logger.info("Brain initialized")
    
    async def process(self, query: str) -> str:
        """Process a query and generate response."""
        if not self.is_ready:
            return "🃏 Still shuffling... one moment."
        
        intent = self._parse_intent(query)
        
        if intent["type"] == "analyze":
            return await self._handle_analyze(intent)
        elif intent["type"] == "equity":
            return await self._handle_equity(intent)
        elif intent["type"] == "range":
            return await self._handle_range(intent)
        elif intent["type"] == "gto":
            return await self._handle_gto(intent)
        elif intent["type"] == "icm":
            return await self._handle_icm(intent)
        elif intent["type"] == "bankroll":
            return await self._handle_bankroll(intent)
        elif intent["type"] == "quote":
            return self.personality.get_quote()
        else:
            return await self._handle_general(query)
    
    def _parse_intent(self, query: str) -> Dict[str, Any]:
        """Parse intent from query."""
        q = query.lower().strip()
        
        if q.startswith("analyze "):
            return {"type": "analyze", "query": query[8:]}
        elif q.startswith("equity "):
            return {"type": "equity", "query": query[7:]}
        elif q.startswith("range "):
            return {"type": "range", "query": query[6:]}
        elif q.startswith("gto "):
            return {"type": "gto", "query": query[4:]}
        elif q.startswith("icm "):
            return {"type": "icm", "query": query[4:]}
        elif q.startswith("bankroll "):
            return {"type": "bankroll", "query": query[9:]}
        elif q == "quote":
            return {"type": "quote"}
        else:
            return {"type": "general", "query": query}
    
    async def _handle_analyze(self, intent: Dict) -> str:
        """Handle hand analysis."""
        query = intent["query"]
        analysis = await self.analyzer.analyze_from_text(query)
        
        response = "🃏 HAND ANALYSIS\n\n"
        response += f"Hand: {analysis.get('hand', 'Unknown')}\n"
        response += f"Board: {analysis.get('board', 'Preflop')}\n\n"
        
        if analysis.get('made_hand'):
            response += f"Made hand: {analysis['made_hand']}\n"
        if analysis.get('draws'):
            response += f"Draws: {', '.join(analysis['draws'])}\n"
        if analysis.get('equity'):
            response += f"Equity: ~{analysis['equity']}%\n"
        
        response += f"\n🎯 Recommendation: {analysis.get('recommendation', 'Need more info')}\n"
        
        if analysis.get('reasoning'):
            response += f"\nReasoning: {analysis['reasoning']}"
        
        return response
    
    async def _handle_equity(self, intent: Dict) -> str:
        """Handle equity calculation."""
        query = intent["query"]
        result = self.equity_calc.calculate_from_text(query)
        
        response = "📊 EQUITY CALCULATION\n\n"
        response += f"{result['hand1']} vs {result['hand2']}\n"
        if result.get('board'):
            response += f"Board: {result['board']}\n"
        response += f"\n{result['hand1']}: {result['equity1']:.1f}%\n"
        response += f"{result['hand2']}: {result['equity2']:.1f}%\n"
        
        if result.get('tie'):
            response += f"Tie: {result['tie']:.1f}%\n"
        
        return response
    
    async def _handle_range(self, intent: Dict) -> str:
        """Handle range query."""
        query = intent["query"]
        result = self.range_manager.get_range_from_text(query)
        
        response = "📋 RANGE RECOMMENDATION\n\n"
        response += f"Position: {result.get('position', 'Unknown')}\n"
        response += f"Action: {result.get('action', 'Open')}\n\n"
        response += f"Range: {result.get('range', 'Unknown')}\n"
        response += f"Hands: {result.get('hands_count', '?')} combos\n"
        response += f"Frequency: {result.get('vpip', '?')}% of hands\n"
        
        return response
    
    async def _handle_gto(self, intent: Dict) -> str:
        """Handle GTO query."""
        query = intent["query"]
        result = await self.gto.solve_from_text(query)
        
        response = "🎯 GTO RECOMMENDATION\n\n"
        response += f"Situation: {result.get('situation', query)}\n\n"
        
        for action in result.get('actions', []):
            response += f"• {action['action']}: {action['frequency']}%"
            if action.get('ev'):
                response += f" (EV: {action['ev']:+.2f}bb)"
            response += "\n"
        
        if result.get('note'):
            response += f"\n💡 {result['note']}"
        
        return response
    
    async def _handle_icm(self, intent: Dict) -> str:
        """Handle ICM calculation."""
        query = intent["query"]
        result = self.icm.calculate_from_text(query)
        
        response = "💰 ICM CALCULATION\n\n"
        response += f"Players: {result.get('players', '?')}\n"
        response += f"Your stack: {result.get('your_stack', '?')}\n\n"
        response += f"Chip EV: ${result.get('chip_ev', '?')}\n"
        response += f"ICM EV: ${result.get('icm_ev', '?')}\n"
        
        if result.get('recommendation'):
            response += f"\n🎯 {result['recommendation']}"
        
        return response
    
    async def _handle_bankroll(self, intent: Dict) -> str:
        """Handle bankroll advice."""
        query = intent["query"]
        try:
            amount = int(query.replace("$", "").replace(",", ""))
        except:
            amount = 1000
        
        result = self.bankroll.recommend(amount)
        
        response = "💵 BANKROLL ADVICE\n\n"
        response += f"Bankroll: ${amount:,}\n\n"
        response += f"Recommended stake: {result['stake']}\n"
        response += f"Buy-ins available: {result['buyins']}\n"
        response += f"Move up at: ${result['move_up']:,}\n"
        response += f"Move down at: ${result['move_down']:,}\n"
        
        return response
    
    async def _handle_general(self, query: str) -> str:
        """Handle general poker questions."""
        return f"🃏 Interesting question about: {query}\n\nTry 'analyze', 'equity', 'range', 'gto', or 'icm' commands for specific help.\n\nType 'help' to see all commands."
