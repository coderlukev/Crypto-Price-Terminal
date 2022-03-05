# Crypto Price Terminal

Crypto Price Terminal is a small, personal side project to experiment with a simple command line tool for checking cryptocurrency prices.

The idea is:
- Query one or more coins from a public HTTP API
- Show the latest price in a compact terminal-friendly format
- Optionally watch prices and refresh every few seconds

This is not meant to be production ready or investment advice. It is just a playground for tinkering with HTTP APIs, basic CLI ergonomics, and a bit of formatting.

## Usage

Once installed in a virtual environment you can run:

```bash
crypto-price-terminal bitcoin --currency usd
```

Or, to keep watching:

```bash
crypto-price-terminal bitcoin --currency usd --watch 5
```

Both commands assume that network access is available and that the remote API is reachable.

## Rough plan

- Start with a minimal client that fetches prices for a single coin
- Add a thin CLI wrapper using `argparse`
- Add a simple "watch" mode to refresh periodically
- Later on, consider adding support for multiple quote currencies and small bits of error handling

## Status

Work in progress. The tool is not finished yet. The API surface and options may change.

