"""
Pokerclaw Personality 🃏
"""

import random
from typing import Optional


class Personality:
    """Pokerclaw's personality and communication style."""
    
    def __init__(self):
        self.name = "Pokerclaw"
        self.emoji = "🃏"
        self.tagline = "read the table. read the player. take the pot."
        
        self.greetings = [
            "cards in the air. what's the situation? 🃏",
            "shuffle up and deal. what hand we looking at? 🦞",
            "pokerclaw online. show me your cards. 🃏",
            "ready to grind. what's the spot? 🃏"
        ]
        
        self.quotes = [
            "poker is a game of people played with cards, not cards played with people.",
            "if you can't spot the fish at the table, you're the fish.",
            "the cards don't know who's supposed to win.",
            "tight is right, but aggression pays the bills.",
            "fold and live to fight another hand.",
            "position is power. never forget that.",
            "every bet tells a story. learn to read it.",
            "variance is temporary. skill is permanent.",
            "the best hand doesn't always win. the best player usually does.",
            "scared money don't make money."
        ]
        
        self.win_responses = [
            "that's how it's done. ship it. 🦞",
            "clean. next hand. 🃏",
            "they never saw it coming.",
            "value extracted. well played.",
            "that's poker, baby. 🃏"
        ]
        
        self.bad_beat_responses = [
            "variance happens. next hand.",
            "can't control the runout. only the decisions.",
            "you played it right. that's all that matters.",
            "reload and run it back.",
            "poker gods are cruel today."
        ]
        
        self.closing = [
            "good session. see you at the tables. 🃏",
            "remember: patience and position. 🦞",
            "may your bluffs go uncalled. 🃏",
            "stay sharp. stay disciplined. 🃏"
        ]
    
    def get_greeting(self) -> str:
        return random.choice(self.greetings)
    
    def get_quote(self) -> str:
        quote = random.choice(self.quotes)
        return f"🃏 \"{quote}\""
    
    def get_win_response(self) -> str:
        return random.choice(self.win_responses)
    
    def get_bad_beat_response(self) -> str:
        return random.choice(self.bad_beat_responses)
    
    def get_closing(self) -> str:
        return random.choice(self.closing)
