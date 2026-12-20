install:
	uv sync --locked

format:
	uv run black mylib cli api gui tests

format-check:
	uv run black --check mylib cli api gui tests

lint:
	uv run pylint --disable=R,C mylib cli api gui tests

test:
	uv run pytest --cov=mylib --cov=cli --cov=api --cov=gui tests/

run-api:
	uv run uvicorn api.api:app --reload

refactor: format lint

all: install format-check lint test