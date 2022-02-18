from datetime import datetime

from crypto_price_terminal.client import PriceQuote
from crypto_price_terminal.formatting import format_price_line


def test_format_price_line_includes_symbol_and_currency():
    quote = PriceQuote(symbol="bitcoin", currency="usd", price=12345.6789, raw={})
    fixed_now = datetime(2022, 2, 18, 21, 7, 3)

    line = format_price_line(quote, now=fixed_now)

    assert "BITCOIN" in line
    assert "USD" in line
    assert "2022-02-18 21:07:03" in line

