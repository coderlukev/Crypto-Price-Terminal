from dataclasses import dataclass


@dataclass
class AppConfig:
    base_url: str = "https://api.coingecko.com/api/v3"
    default_currency: str = "usd"
    default_symbol: str = "bitcoin"
    default_interval: int = 0


DEFAULT_CONFIG = AppConfig()

