from typing import Any
from pathlib import Path

class Config:
    _isinstance = None
    _dictionary = {}

    def __new__(cls):
        if cls._isinstance is None:
            cls._isinstance = super(Config, cls).__new__(cls)

            config_path = Path(__file__).parents[4] / 'resources' / 'urls.properties'

            if not config_path.exists():
                raise FileNotFoundError(f'{config_path} does not exist')

            with open(config_path) as f:
                for line in f:
                    if '=' in line:
                        key, value = line.split('=', 1)
                        cls._dictionary[key.strip()] = value.strip()
        return cls._isinstance

    @classmethod
    def fetch(cls, key: str, default_value: Any = None) -> Any:
        Config()
        return Config._dictionary.get(key, default_value)

