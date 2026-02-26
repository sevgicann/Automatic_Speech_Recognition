"""
Configuration management
"""

from pathlib import Path
from typing import Dict, Any
import json


class Config:
    """Application configuration"""
    
    DEFAULTS = {
        "audio": {
            "format": "wav",
            "bitrate": "320k"
        },
        "whisper": {
            "model_size": "base",
            "device": "auto",
            "compute_type": "auto",
            "language": None  # Auto-detect
        },
        "subtitle": {
            "format": "srt",
            "chars_per_line": 42
        },
        "paths": {
            "output": "./output",
            "temp": "./temp"
        }
    }
    
    def __init__(self, config_file: str = None):
        """
        Initialize configuration
        
        Args:
            config_file: Path to JSON configuration file (optional)
        """
        self.config = self.DEFAULTS.copy()
        
        if config_file and Path(config_file).exists():
            self.load_from_file(config_file)
    
    def load_from_file(self, config_file: str) -> None:
        """Load configuration from file"""
        with open(config_file, 'r') as f:
            user_config = json.load(f)
            self._deep_update(self.config, user_config)
    
    @staticmethod
    def _deep_update(original: Dict, update: Dict) -> None:
        """Deep update dictionary"""
        for key, value in update.items():
            if isinstance(value, dict) and key in original and isinstance(original[key], dict):
                Config._deep_update(original[key], value)
            else:
                original[key] = value
    
    def get(self, key: str, default: Any = None) -> Any:
        """Get configuration value using dot notation"""
        keys = key.split('.')
        value = self.config
        
        for k in keys:
            if isinstance(value, dict):
                value = value.get(k)
                if value is None:
                    return default
            else:
                return default
        
        return value
    
    def set(self, key: str, value: Any) -> None:
        """Set configuration value using dot notation"""
        keys = key.split('.')
        config = self.config
        
        for k in keys[:-1]:
            if k not in config:
                config[k] = {}
            config = config[k]
        
        config[keys[-1]] = value
    
    def to_dict(self) -> Dict:
        """Get configuration as dictionary"""
        return self.config
