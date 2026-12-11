[![CI](https://github.com/alopalm/MLOps-Lab1/actions/workflows/CI.yml/badge.svg)](https://github.com/alopalm/MLOps-Lab1/actions/workflows/CI.yml)

# MLOps-Lab1

First lab of the MLOps course. This project implements the initial stage of an image classification application, focusing on clean project organization, dependency management, automated testing, code quality checks, and Continuous Integration (CI) with GitHub Actions.

## Features

* **Core Logic (`mylib`):** Reusable Python library for image preprocessing (resizing) and class prediction (random class selection in Lab 1).
* **Command Line Interface (`cli`):** Interactive CLI built with `click` to run predictions and resize images from the terminal.
* **REST API (`api`):** Microservice built with `FastAPI` exposing a home page (`/`), a health check endpoint (`/health`), and image processing endpoints (`/predict`, `/resize`) with interactive Swagger documentation (`/docs`).
* **Dependency & Task Management:** Fixed Python 3.13 environment managed with `uv` (`uv.lock`) and automated tasks via `Makefile`.
* **Quality & CI:** Automated formatting (`black`), linting (`pylint`), and unit/integration testing with coverage (`pytest`, `pytest-cov`) executed on every push via GitHub Actions.

## Project Structure

```text
MLOps-Lab1/
├── .github/workflows/
│   └── CI.yml
├── api/
│   ├── __init__.py
│   └── api.py
├── cli/
│   ├── __init__.py
│   └── cli.py
├── mylib/
│   ├── __init__.py
│   └── ...
├── templates/
│   └── home.html
├── tests/
│   ├── test_api.py
│   ├── test_cli.py
│   └── test_logic.py
├── .gitignore
├── .python-version
├── LICENSE
├── Makefile
├── pyproject.toml
├── README.md
└── uv.lock
