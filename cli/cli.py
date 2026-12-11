"""Command Line Interface for image classification and preprocessing."""

import click
from PIL import Image
from mylib.logic import predict_class, resize_image, to_grayscale


@click.group()
def cli():
    """CLI for image classification and preprocessing."""


@cli.command()
@click.argument("image_path", type=click.Path(exists=True))
def predict(image_path):
    """Predict the class of an image."""
    with Image.open(image_path) as img:
        result = predict_class(img)
    click.echo(f"Predicted class: {result}")


@cli.command()
@click.argument("image_path", type=click.Path(exists=True))
@click.argument("width", type=int)
@click.argument("height", type=int)
@click.argument("output_path", type=click.Path())
def resize(image_path, width, height, output_path):
    """Resize an image and save it to output_path."""
    with Image.open(image_path) as img:
        resized = resize_image(img, width, height)
        resized.save(output_path)
    click.echo(f"Image resized to {width}x{height} and saved to {output_path}")


@cli.command()
@click.argument("image_path", type=click.Path(exists=True))
@click.argument("output_path", type=click.Path())
def grayscale(image_path, output_path):
    """Convert an image to grayscale and save it to output_path."""
    with Image.open(image_path) as img:
        gray = to_grayscale(img)
        gray.save(output_path)
    click.echo(f"Image converted to grayscale and saved to {output_path}")


if __name__ == "__main__":
    cli()
