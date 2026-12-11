"""Tests for core image logic."""

from PIL import Image
import pytest
from mylib.logic import CLASSES, predict_class, resize_image, to_grayscale


def test_predict_class_valid():
    img = Image.new("RGB", (100, 100), color="blue")
    result = predict_class(img)
    assert result in CLASSES


def test_predict_class_invalid():
    with pytest.raises(ValueError):
        predict_class("not_an_image")


def test_resize_image_valid():
    img = Image.new("RGB", (100, 100), color="green")
    resized = resize_image(img, 50, 30)
    assert resized.size == (50, 30)


def test_resize_image_invalid_dimensions():
    img = Image.new("RGB", (100, 100), color="green")
    with pytest.raises(ValueError):
        resize_image(img, -10, 50)
    with pytest.raises(ValueError):
        resize_image(img, 50, 0)


def test_to_grayscale_valid():
    img = Image.new("RGB", (100, 100), color="red")
    gray = to_grayscale(img)
    assert gray.mode == "L"


def test_to_grayscale_invalid():
    with pytest.raises(ValueError):
        to_grayscale("not_an_image")
