"""Core logic for image classification and preprocessing."""

import random
from PIL import Image

CLASSES = ["cat", "dog", "bird", "car", "flower"]


def predict_class(image: Image.Image) -> str:
    """Return a random class label for the given image."""
    if not isinstance(image, Image.Image):
        raise ValueError("Input must be a PIL Image")
    return random.choice(CLASSES)


def resize_image(image: Image.Image, width: int, height: int) -> Image.Image:
    """Resize the image to the specified width and height."""
    if width <= 0 or height <= 0:
        raise ValueError("Width and height must be positive integers")
    return image.resize((width, height))


def to_grayscale(image: Image.Image) -> Image.Image:
    """Convert the image to grayscale."""
    if not isinstance(image, Image.Image):
        raise ValueError("Input must be a PIL Image")
    return image.convert("L")
