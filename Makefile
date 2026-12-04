PYTHON ?= python

.PHONY: install run lint format format-check typecheck fullcheck test fulltest precommit

install:
	$(PYTHON) -m pip install -r requirements-dev.txt

run:
	$(PYTHON) main.py --help

lint:
	$(PYTHON) -m ruff check .

format:
	$(PYTHON) -m ruff format .

format-check:
	$(PYTHON) -m ruff format --check .

typecheck:
	$(PYTHON) -m pyright

fullcheck: lint format-check typecheck

test:
	$(PYTHON) -m unittest discover -s tests -v

fulltest: fullcheck test

precommit:
	$(PYTHON) -m pre_commit install --hook-type pre-commit --hook-type pre-push
