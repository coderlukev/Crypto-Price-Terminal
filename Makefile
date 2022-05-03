PYTHON ?= python3

.PHONY: lint
lint:
	$(PYTHON) -m compileall crypto_price_terminal

.PHONY: test
test:
	$(PYTHON) -m pytest -q

