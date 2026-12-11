"""Tests for the FastAPI application."""

import io
from fastapi.testclient import TestClient
from PIL import Image
import pytest
from api.api import app


@pytest.fixture
def client():
    return TestClient(app)


def create_test_image_bytes():
    img = Image.new("RGB", (100, 100), color="red")
    img_bytes = io.BytesIO()
    img.save(img_bytes, format="JPEG")
    img_bytes.seek(0)
    return img_bytes


def test_home(client):
    response = client.get("/")
    assert response.status_code == 200
    assert "Welcome to the Image Classifier API" in response.text


def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_predict_valid(client):
    img_bytes = create_test_image_bytes()
    response = client.post(
        "/predict",
        files={"file": ("test.jpg", img_bytes, "image/jpeg")},
    )
    assert response.status_code == 200
    assert "prediction" in response.json()


def test_predict_invalid_file(client):
    response = client.post(
        "/predict",
        files={"file": ("bad.txt", io.BytesIO(b"not an image"), "text/plain")},
    )
    assert response.status_code == 400


def test_resize_valid(client):
    img_bytes = create_test_image_bytes()
    response = client.post(
        "/resize",
        files={"file": ("test.jpg", img_bytes, "image/jpeg")},
        data={"width": "50", "height": "50"},
    )
    assert response.status_code == 200
    assert response.headers["content-type"] == "image/jpeg"


def test_resize_invalid_dimensions(client):
    img_bytes = create_test_image_bytes()
    response = client.post(
        "/resize",
        files={"file": ("test.jpg", img_bytes, "image/jpeg")},
        data={"width": "-10", "height": "50"},
    )
    assert response.status_code == 400
