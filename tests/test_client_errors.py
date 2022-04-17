import json
from types import SimpleNamespace

import pytest

from crypto_price_terminal.client import PriceClient, PriceClientError


class _DummyResponse:
    def __init__(self, payload: object):
        self._data = json.dumps(payload).encode("utf-8")

    def read(self) -> bytes:
        return self._data

    def __enter__(self) -> "._DummyResponse":
        return self

    def __exit__(self, exc_type, exc, tb) -> None:
        return None


def test_unknown_symbol_raises_error(monkeypatch: pytest.MonkeyPatch):
    def fake_urlopen(url, timeout=10):
        return _DummyResponse({"other": {"usd": 1}})

    monkeypatch.setattr("urllib.request.urlopen", fake_urlopen)

    client = PriceClient()

    with pytest.raises(PriceClientError):
        client.get_simple_price("bitcoin", "usd")


def test_bad_payload_type_raises(monkeypatch: pytest.MonkeyPatch):
    def fake_urlopen(url, timeout=10):
        return _DummyResponse({"bitcoin": {"usd": "not-a-number"}})

    monkeypatch.setattr("urllib.request.urlopen", fake_urlopen)

    client = PriceClient()

    with pytest.raises(PriceClientError):
        client.get_simple_price("bitcoin", "usd")

