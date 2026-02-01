"""
Pokerclaw X Bot Integration 🃏
"""

import asyncio
import tweepy
from typing import Optional, List, Dict

from ..core.brain import PokerclawBrain
from ..utils.logger import Logger
from ..utils.config import Config

logger = Logger("x_bot")


class PokerclawXBot:
    """X/Twitter integration for Pokerclaw."""
    
    def __init__(self, config: Config, brain: PokerclawBrain):
        self.config = config
        self.brain = brain
        self.client = None
        self.is_running = False
        self.bot_username = "pokerclaw"
    
    async def initialize(self):
        """Initialize X API client."""
        logger.info("Initializing X bot...")
        
        self.client = tweepy.Client(
            bearer_token=self.config.get("X_BEARER_TOKEN"),
            consumer_key=self.config.get("X_API_KEY"),
            consumer_secret=self.config.get("X_API_SECRET"),
            access_token=self.config.get("X_ACCESS_TOKEN"),
            access_token_secret=self.config.get("X_ACCESS_SECRET"),
            wait_on_rate_limit=True
        )
        
        logger.info("X bot initialized")
    
    async def start(self):
        """Start the bot."""
        logger.info("Starting X bot...")
        self.is_running = True
        
        while self.is_running:
            await self.process_mentions()
            await asyncio.sleep(60)
    
    async def stop(self):
        """Stop the bot."""
        self.is_running = False
    
    async def process_mentions(self):
        """Process mentions and respond."""
        try:
            # Get mentions and process with brain
            pass
        except Exception as e:
            logger.error(f"Error processing mentions: {e}")
    
    async def post_tweet(self, text: str) -> Optional[int]:
        """Post a tweet."""
        try:
            response = self.client.create_tweet(text=text)
            if response and response.data:
                return int(response.data['id'])
        except Exception as e:
            logger.error(f"Failed to post tweet: {e}")
        return None
    
    async def post_hand_analysis(self, analysis: Dict):
        """Post a hand analysis thread."""
        tweets = []
        
        tweets.append(
            f"🃏 HAND ANALYSIS\n\n"
            f"Hand: {analysis['hand']}\n"
            f"Board: {analysis['board']}\n\n"
            f"Made: {analysis.get('made_hand', 'N/A')}\n"
            f"Equity: ~{analysis.get('equity', '?')}%"
        )
        
        if analysis.get('draws'):
            tweets.append(
                f"📊 DRAWS:\n\n" +
                "\n".join(f"• {d}" for d in analysis['draws'])
            )
        
        tweets.append(
            f"🎯 RECOMMENDATION: {analysis['recommendation']}\n\n"
            f"{analysis.get('reasoning', '')}\n\n"
            f"#poker 🦞"
        )
        
        # Post thread
        reply_to = None
        for tweet in tweets:
            tweet_id = await self.post_tweet(tweet if not reply_to else tweet)
            reply_to = tweet_id
