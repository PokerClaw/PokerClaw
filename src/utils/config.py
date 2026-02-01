"""Pokerclaw Configuration"""

import os
from dotenv import load_dotenv


class Config:
    def __init__(self):
        load_dotenv()
    
    def get(self, key: str, default=None):
        return os.getenv(key, default)
    
    def has_x_credentials(self) -> bool:
        return all([
            self.get("X_API_KEY"),
            self.get("X_API_SECRET"),
            self.get("X_ACCESS_TOKEN"),
            self.get("X_ACCESS_SECRET"),
            self.get("X_BEARER_TOKEN")
        ])
    
    def has_moltbook_credentials(self) -> bool:
        return bool(self.get("MOLTBOOK_API_KEY"))
