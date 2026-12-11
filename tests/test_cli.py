"""Tests for the CLI."""

from click.testing import CliRunner
from PIL import Image
import pytest
from cli.cli import cli


@pytest.fixture
def runner():
    return CliRunner()


def test_cli_predict(runner, tmp_path):
    img_path = tmp_path / "test.jpg"
    Image.new("RGB", (100, 100), color="red").save(img_path)

    result = runner.invoke(cli, ["predict", str(img_path)])
    assert result.exit_code == 0
    assert "Predicted class:" in result.output


def test_cli_resize(runner, tmp_path):
    img_path = tmp_path / "test.jpg"
    out_path = tmp_path / "resized.jpg"
    Image.new("RGB", (100, 100), color="red").save(img_path)

    result = runner.invoke(cli, ["resize", str(img_path), "50", "40", str(out_path)])
    assert result.exit_code == 0
    assert out_path.exists()
    with Image.open(out_path) as resized:
        assert resized.size == (50, 40)


def test_cli_grayscale(runner, tmp_path):
    img_path = tmp_path / "test.jpg"
    out_path = tmp_path / "gray.jpg"
    Image.new("RGB", (100, 100), color="red").save(img_path)

    result = runner.invoke(cli, ["grayscale", str(img_path), str(out_path)])
    assert result.exit_code == 0
    assert out_path.exists()
