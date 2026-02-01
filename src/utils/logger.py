"""Pokerclaw Logger"""

import logging
import sys


class Logger:
    def __init__(self, name: str):
        self.logger = logging.getLogger(f"pokerclaw.{name}")
        self.logger.setLevel(logging.INFO)
        
        if not self.logger.handlers:
            handler = logging.StreamHandler(sys.stdout)
            handler.setFormatter(logging.Formatter(
                "🃏 [%(asctime)s] %(name)s | %(levelname)s | %(message)s",
                datefmt="%H:%M:%S"
            ))
            self.logger.addHandler(handler)
    
    def info(self, msg): self.logger.info(msg)
    def error(self, msg): self.logger.error(msg)
    def debug(self, msg): self.logger.debug(msg)
    def warning(self, msg): self.logger.warning(msg)
