#!/usr/bin/env python3
"""
Pokerclaw - AI Poker Companion 🃏🦞
Main entry point

Usage:
    python src/main.py
    python src/main.py --mode terminal
    python src/main.py --mode x
"""

import argparse
import asyncio
import signal
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from core.brain import PokerclawBrain
from core.personality import Personality
from integrations.x_bot import PokerclawXBot
from integrations.moltbook_bot import PokerclawMoltbot
from utils.logger import Logger
from utils.config import Config

logger = Logger("main")

ASCII_BANNER = """
██████╗  ██████╗ ██╗  ██╗███████╗██████╗  ██████╗██╗      █████╗ ██╗    ██╗
██╔══██╗██╔═══██╗██║ ██╔╝██╔════╝██╔══██╗██╔════╝██║     ██╔══██╗██║    ██║
██████╔╝██║   ██║█████╔╝ █████╗  ██████╔╝██║     ██║     ███████║██║ █╗ ██║
██╔═══╝ ██║   ██║██╔═██╗ ██╔══╝  ██╔══██╗██║     ██║     ██╔══██║██║███╗██║
██║     ╚██████╔╝██║  ██╗███████╗██║  ██║╚██████╗███████╗██║  ██║╚███╔███╔╝
╚═╝      ╚═════╝ ╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝ ╚═════╝╚══════╝╚═╝  ╚═╝ ╚══╝╚══╝

        AI Poker Companion v1.0.0
        "read the table. read the player. take the pot." 🃏🦞
"""


class Pokerclaw:
    """Main Pokerclaw application."""
    
    def __init__(self):
        self.config = Config()
        self.personality = Personality()
        self.brain = PokerclawBrain(self.config, self.personality)
        self.x_bot = None
        self.moltbook_bot = None
        self.running = False
    
    async def initialize(self):
        """Initialize all components."""
        logger.info("Initializing Pokerclaw...")
        
        await self.brain.initialize()
        
        if self.config.has_x_credentials():
            self.x_bot = PokerclawXBot(self.config, self.brain)
            await self.x_bot.initialize()
            logger.info("X integration initialized")
        
        if self.config.has_moltbook_credentials():
            self.moltbook_bot = PokerclawMoltbot(self.config, self.brain)
            await self.moltbook_bot.initialize()
            logger.info("Moltbook integration initialized")
        
        logger.info("Pokerclaw initialized successfully")
    
    async def run_terminal_mode(self):
        """Run interactive terminal."""
        print(ASCII_BANNER)
        print(self.personality.get_greeting())
        print()
        self._print_help()
        
        while self.running:
            try:
                query = input("🃏 pokerclaw> ").strip()
                
                if not query:
                    continue
                
                if query.lower() in ['exit', 'quit', 'q']:
                    print(self.personality.get_closing())
                    break
                
                if query.lower() == 'help':
                    self._print_help()
                    continue
                
                response = await self.brain.process(query)
                print(f"\n{response}\n")
                
            except KeyboardInterrupt:
                print(f"\n{self.personality.get_closing()}")
                break
            except EOFError:
                break
    
    async def run_x_mode(self):
        """Run X bot only."""
        if not self.x_bot:
            logger.error("X credentials not configured")
            return
        await self.x_bot.start()
    
    async def run_all(self):
        """Run all integrations."""
        tasks = []
        if self.x_bot:
            tasks.append(self.x_bot.start())
        if self.moltbook_bot:
            tasks.append(self.moltbook_bot.start())
        
        if tasks:
            await asyncio.gather(*tasks)
        else:
            await self.run_terminal_mode()
    
    def _print_help(self):
        """Print help message."""
        print("""
🃏 POKERCLAW COMMANDS:

  analyze [hand] on [board]    - Analyze a hand situation
  equity [hand1] vs [hand2]    - Calculate equity
  range [position] [action]    - Get recommended range
  gto [situation]              - GTO recommendation
  icm [stacks] [payouts]       - ICM calculation
  bankroll [amount]            - Bankroll advice
  quote                        - Poker wisdom
  help                         - Show this help
  exit                         - Leave the table

EXAMPLES:

  analyze AhKh on QhJh2c villain bets 75%
  equity AKs vs QQ
  range BTN open
  gto facing 3bet with JJ
  bankroll 5000
""")
    
    async def shutdown(self):
        """Graceful shutdown."""
        logger.info("Shutting down Pokerclaw...")
        self.running = False
        if self.x_bot:
            await self.x_bot.stop()
        if self.moltbook_bot:
            await self.moltbook_bot.stop()


async def main():
    parser = argparse.ArgumentParser(description="Pokerclaw - AI Poker Companion")
    parser.add_argument('--mode', choices=['all', 'x', 'moltbook', 'terminal'], default='terminal')
    args = parser.parse_args()
    
    pokerclaw = Pokerclaw()
    
    def signal_handler(sig, frame):
        asyncio.create_task(pokerclaw.shutdown())
        sys.exit(0)
    
    signal.signal(signal.SIGINT, signal_handler)
    signal.signal(signal.SIGTERM, signal_handler)
    
    try:
        await pokerclaw.initialize()
        pokerclaw.running = True
        
        if args.mode == 'x':
            await pokerclaw.run_x_mode()
        elif args.mode == 'terminal':
            await pokerclaw.run_terminal_mode()
        else:
            await pokerclaw.run_all()
    finally:
        await pokerclaw.shutdown()


if __name__ == "__main__":
    asyncio.run(main())
