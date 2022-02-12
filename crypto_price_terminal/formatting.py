from datetime import datetime

from .client import PriceQuote


def format_price_line(quote: PriceQuote, now: datetime | None = None) -> str:
    current = now or datetime.utcnow()
    timestamp = current.strftime("%Y-%m-%d %H:%M:%S")
    symbol = quote.symbol.upper()
    currency = quote.currency.upper()
    price_str = f"{quote.price:,.4f}"
    return f"[{timestamp}] {symbol} = {price_str} {currency}"

