
import gradio as gr
import numpy as np
import joblib

from PIL import Image, ImageOps
from pathlib import Path


# =====================================
# 1. Load trained model
# =====================================

MODEL_PATH = Path(__file__).resolve().parent / "digit_model.joblib"

try:
    model = joblib.load(MODEL_PATH)
    print("Model loaded successfully!")

except FileNotFoundError:
    print("Error: digit_model.joblib was not found.")
    model = None

except Exception as e:
    print("Unable to load model:", e)
    model = None


# =====================================
# 2. Image preprocessing
# =====================================

def preprocess(image):

    if image is None:
        raise ValueError("Please draw or upload a digit.")

    if isinstance(image, dict):
        image = image.get("composite")

    if image is None:
        raise ValueError("The drawing canvas is empty.")

    if isinstance(image, np.ndarray):
        image = Image.fromarray(image)

    image = image.convert("RGBA")

    background = Image.new(
        "RGBA", image.size, "white"
    )

    image = Image.alpha_composite(
        background, image
    )

    image = image.convert("L")

    pixels = np.array(image)

    border = np.concatenate([
        pixels[0, :],
        pixels[-1, :],
        pixels[:, 0],
        pixels[:, -1]
    ])

    if border.mean() > 127:
        image = ImageOps.invert(image)

    if np.array(image).max() < 20:
        raise ValueError(
            "Please draw or upload a visible digit."
        )

    image = image.resize(
        (28, 28),
        Image.Resampling.LANCZOS
    )

    image = np.array(
        image, dtype=np.float32
    ) / 255.0

    image = image.reshape(1, 784)

    return image


# =====================================
# 3. Prediction function
# =====================================

def predict_digit(image):

    if model is None:
        return None, "Model file is missing or could not be loaded."

    try:

        processed_image = preprocess(image)

        probabilities = model.predict_proba(
            processed_image
        )[0]

        results = {
            str(digit): float(probability)
            for digit, probability in zip(
                model.classes_,
                probabilities
            )
        }

        predicted_digit = model.classes_[
            np.argmax(probabilities)
        ]

        print("Input Shape:", processed_image.shape)
        print("Minimum Pixel:", processed_image.min())
        print("Maximum Pixel:", processed_image.max())

        return results, f"Predicted digit: {predicted_digit}"

    except ValueError as e:
        return None, str(e)

    except Exception as e:
        print("Prediction error:", e)
        return None, "Unable to process this image. Please try another image."


# =====================================
# 4. Handle uploaded files
# =====================================

def predict_upload(file):

    if file is None:
        return None, "Please upload an image."

    try:

        with Image.open(file) as image:
            return predict_digit(image.copy())

    except Exception:
        return None, "Invalid image file. Please upload a valid PNG or JPG image."


# =====================================
# 5. Drawing interface
# =====================================

draw_interface = gr.Interface(

    fn=predict_digit,

    inputs=gr.Sketchpad(
        type="pil",
        label="Draw a digit from 0 to 9"
    ),

    outputs=[
        gr.Label(
            num_top_classes=3,
            label="Top 3 Predictions"
        ),

        gr.Textbox(
            label="Prediction Status"
        )
    ],

    title="Draw a Handwritten Digit",

    description="Draw a single digit and click Submit.",

    flagging_mode="never"
)


# =====================================
# 6. Upload interface
# =====================================

upload_interface = gr.Interface(

    fn=predict_upload,

    inputs=gr.File(
        label="Upload a handwritten digit image",
        type="filepath"
    ),

    outputs=[
        gr.Label(
            num_top_classes=3,
            label="Top 3 Predictions"
        ),

        gr.Textbox(
            label="Prediction Status"
        )
    ],

    title="Upload a Handwritten Digit",

    description="Upload a clear image containing one digit.",

    flagging_mode="never"
)


# =====================================
# 7. Combine both interfaces
# =====================================

app = gr.TabbedInterface(

    [draw_interface, upload_interface],

    ["Draw Digit", "Upload Image"],

    title="Handwritten Digit Recognition"
)


# =====================================
# 8. Launch application
# =====================================

if __name__ == "__main__":
    app.launch()
