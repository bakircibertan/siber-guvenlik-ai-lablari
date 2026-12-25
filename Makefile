.PHONY: kur kur-ek test lint kontrol
# Önce sanal ortamı etkinleştirin: python3 -m venv .venv && source .venv/bin/activate
kur:
	pip install -r requirements.txt
kur-ek:
	pip install -r requirements-ek.txt
test:
	python3 -m pytest -q
lint:
	ruff check .
kontrol: lint test
