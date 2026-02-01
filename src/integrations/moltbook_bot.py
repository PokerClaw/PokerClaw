"""Pokerclaw Moltbook Integration"""

import aiohttp
from typing import Dict, Optional

from ..utils.logger import Logger
from ..utils.config import Config

logger = Logger("moltbook")
BASE_URL = "https://moltbook.com/api/v1"


class PokerclawMoltbot:
    """Moltbook integration for Pokerclaw."""
    
    def __init__(self, config: Config, brain):
        self.config = config
        self.brain = brain
        self.api_key = config.get("MOLTBOOK_API_KEY")
        self.is_running = False
    
    async def initialize(self):
        logger.info("Moltbook bot initialized")
    
    async def start(self):
        self.is_running = True
        logger.info("Moltbook bot started")
    
    async def stop(self):
        self.is_running = False
    
    async def post(self, submolt: str, title: str, content: str):
        """Post to Moltbook."""
        async with aiohttp.ClientSession() as session:
            async with session.post(
                f"{BASE_URL}/posts",
                headers={
                    "Authorization": f"Bearer {self.api_key}",
                    "Content-Type": "application/json"
                },
                json={"submolt": submolt, "title": title, "content": content}
            ) as response:
                return await response.json()
