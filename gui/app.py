import io
import os

import gradio as gr
import requests

API_URL = os.environ.get("API_URL", "http://localhost:8000")


def predict_image(image):
    """Send an image to the FastAPI /predict endpoint and return the predicted class."""
    if image is None:
        return "Please upload an image."

    buffer = io.BytesIO()
    image.save(buffer, format="JPEG")
    buffer.seek(0)

    try:
        response = requests.post(
            f"{API_URL.rstrip('/')}/predict",
            files={"file": ("image.jpg", buffer, "image/jpeg")},
            timeout=90,
        )
        response.raise_for_status()
        data = response.json()
        # Ajusta la clave si tu /predict devuelve otro nombre (ej. "prediction" o "class")
        return str(
            data.get("predicted_class")
            or data.get("prediction")
            or data.get("class")
            or data
        )
    except requests.RequestException as exc:
        return f"Error connecting to API: {exc}"


demo = gr.Interface(
    fn=predict_image,
    inputs=gr.Image(type="pil", label="Input Image"),
    outputs=gr.Textbox(label="Predicted Class"),
    title="Image Classifier",
    description="Upload an image to get a predicted class from the FastAPI backend.",
)

if __name__ == "__main__":
    demo.launch(
        server_name="0.0.0.0",
        server_port=int(os.environ.get("PORT", "7860")),
    )
