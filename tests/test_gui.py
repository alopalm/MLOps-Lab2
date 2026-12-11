"""Unit tests for the Gradio GUI application."""

from unittest.mock import MagicMock, patch
from PIL import Image

from gui.app import predict_image


def test_predict_image_none():
    """Return a prompt message when no image is provided."""
    result = predict_image(None)
    assert result == "Please upload an image."


@patch("gui.app.requests.post")
def test_predict_image_success(mock_post):
    """Return predicted class label when API responds with 200."""
    mock_response = MagicMock()
    mock_response.status_code = 200
    mock_response.json.return_value = {"predicted_class": "cat"}
    mock_response.raise_for_status.return_value = None
    mock_post.return_value = mock_response

    img = Image.new("RGB", (10, 10), color="red")
    result = predict_image(img)

    assert result == "cat"
    mock_post.assert_called_once()


@patch("gui.app.requests.post")
def test_predict_image_request_error(mock_post):
    """Return a readable error message when request fails."""
    import requests

    mock_post.side_effect = requests.RequestException("Connection refused")
    img = Image.new("RGB", (10, 10), color="blue")

    result = predict_image(img)

    assert "Error connecting to API:" in result
