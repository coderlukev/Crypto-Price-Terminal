import json
from dataclasses import dataclass
from typing import Any, Dict, Optional

import urllib.error
import urllib.parse
import urllib.request


@dataclass
class PriceQuote:
    symbol: str
    currency: str
    price: float
    raw: Dict[str, Any]


class PriceClientError(Exception):
    pass


class PriceClient:
    """
    Tiny wrapper around a public HTTP API for crypto prices.

    The implementation uses urllib instead of third party
    dependencies to keep the project lightweight.
    """

    def __init__(self, base_url: str = "https://api.coingecko.com/api/v3"):
        self.base_url = base_url.rstrip("/")

    def _request(self, path: str, params: Optional[Dict[str, str]] = None) -> Any:
        query = ""
        if params:
            query = "?" + urllib.parse.urlencode(params)
        url = f"{self.base_url}{path}{query}"

        try:
            with urllib.request.urlopen(url, timeout=10) as response:
                data = response.read()
        except (urllib.error.URLError, TimeoutError) as exc:
            raise PriceClientError(f"request failed: {exc}") from exc

        try:
            return json.loads(data.decode("utf-8"))
        except json.JSONDecodeError as exc:
            raise PriceClientError("failed to decode response") from exc

    def get_simple_price(self, symbol: str, currency: str = "usd") -> PriceQuote:
        payload = self._request(
            "/simple/price",
            {
                "ids": symbol,
                "vs_currencies": currency,
            },
        )

        if symbol not in payload:
            raise PriceClientError(f"symbol '{symbol}' not in response")

        symbol_data = payload[symbol]
        if currency not in symbol_data:
            raise PriceClientError(f"currency '{currency}' not in response")

        value = symbol_data[currency]
        try:
            price = float(value)
        except (TypeError, ValueError) as exc:
            raise PriceClientError("unexpected price type") from exc

        return PriceQuote(symbol=symbol, currency=currency, price=price, raw=payload)

