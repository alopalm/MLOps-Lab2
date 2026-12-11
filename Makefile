install:
	uv sync --locked

format:
	uv run black mylib cli api tests

format-check:
	uv run black --check mylib cli api tests

lint:
	uv run pylint --disable=R,C mylib cli api

test:
	uv run pytest --cov=mylib --cov=cli --cov=api tests/

refactor: format lint

all: install format-check lint test

run-api:
	uv run python -m api.api