import argparse
import sys
import time
from typing import Iterable

from .client import PriceClient, PriceClientError
from .formatting import format_price_line


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="crypto-price-terminal",
        description="Quickly inspect cryptocurrency prices from the terminal.",
    )
    parser.add_argument("symbol", help="coin symbol, for example 'bitcoin'")
    parser.add_argument(
        "-c",
        "--currency",
        default="usd",
        help="quote currency, defaults to 'usd'",
    )
    parser.add_argument(
        "-w",
        "--watch",
        type=int,
        default=0,
        metavar="SECONDS",
        help="if set, refresh every N seconds",
    )
    return parser


def _loop(interval: int) -> Iterable[None]:
    yield None
    while interval > 0:
        time.sleep(interval)
        yield None


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    client = PriceClient()

    for _ in _loop(args.watch):
        try:
            quote = client.get_simple_price(args.symbol, args.currency)
        except PriceClientError as exc:
            sys.stderr.write(f"error: {exc}\n")
            return 1

        line = format_price_line(quote)
        sys.stdout.write(line + "\n")
        sys.stdout.flush()

        if args.watch <= 0:
            break

    return 0


if __name__ == "__main__":
    raise SystemExit(main())

