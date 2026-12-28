import gradio as gr
import numpy as np
import joblib

from tensorflow import keras

from PIL import Image, ImageOps

from pathlib import Path


# =====================================
# 1. Load trained model
# =====================================

BASE_DIR = Path(__file__).resolve().parent

SVC_PATH = BASE_DIR / "digit_model.joblib"

CNN_PATH = BASE_DIR / "digit_cnn.keras"

svc_model = None
cnn_model = None

try:

    svc_model = joblib.load(SVC_PATH)

    print("SVC Model Loaded Successfully")

except Exception as e:

    print("SVC Model Loading Error:", e)


try:

    cnn_model = keras.models.load_model(

        CNN_PATH,

        compile=False

    )

    print("CNN Model Loaded Successfully")

except Exception as e:

    print("CNN Model Loading Error:", e)


# =====================================
# 2. Image preprocessing
# =====================================

def preprocess(image):

    if image is None:
        raise ValueError("Please draw or upload a digit.")

    # Extract image from Gradio sketchpad
    if isinstance(image, dict):
        image = image.get("composite")

    if image is None:
        raise ValueError("The drawing canvas is empty.")

    # Convert NumPy array to PIL image
    if isinstance(image, np.ndarray):
        image = Image.fromarray(image)

    # Handle transparent backgrounds
    image = image.convert("RGBA")

    background = Image.new(
        "RGBA", image.size, "white"
    )

    image = Image.alpha_composite(
        background, image
    )

    # Convert to grayscale
    image = image.convert("L")

    # Check background brightness
    pixels = np.array(image)

    border = np.concatenate([
        pixels[0, :],
        pixels[-1, :],
        pixels[:, 0],
        pixels[:, -1]
    ])

    # Invert white backgrounds
    if border.mean() > 127:
        image = ImageOps.invert(image)

    # Check for empty images
    if np.array(image).max() < 20:
        raise ValueError("Please draw a visible digit.")

    # Resize to MNIST dimensions
    # Find digit boundaries
    bounding_box = image.point(
        lambda p: 255 if p > 30 else 0
    ).getbbox()

    if bounding_box is None:
        raise ValueError("No digit detected.")

    # Crop the digit
    image = image.crop(bounding_box)

    # Preserve aspect ratio
    image.thumbnail(
        (20, 20),
    Image.Resampling.LANCZOS
    )

    # Create a black 28x28 canvas
    canvas = Image.new("L", (28, 28), 0)

    # Calculate centre position
    x = (28 - image.width) // 2
    y = (28 - image.height) // 2

    canvas.paste(image, (x, y))
 
    image = canvas

    # Normalize pixel values
    image = np.array(image, dtype=np.float32)
    image = image / 255.0

    # Flatten image
    image = image.reshape(1, 784)

    return image


# =====================================
# 3. Prediction function
# =====================================

def predict_digit(image, selected_model):

    try:

        processed_image = preprocess(image)

        if selected_model == "SVC":

            if svc_model is None:

                return None, "SVC model is unavailable."

            model_input = processed_image.reshape(1, 784)

            probabilities = svc_model.predict_proba(

                model_input

            )[0]

            classes = svc_model.classes_

        elif selected_model == "CNN":

            if cnn_model is None:

                return None, "CNN model is unavailable."

            model_input = processed_image.reshape(

                1, 28, 28, 1

            )

            probabilities = cnn_model.predict(

                model_input,

                verbose=0

            )[0]

            classes = np.arange(10)

        else:

            return None, "Please select a valid model."

        results = {

            str(digit): float(probability)

            for digit, probability in zip(

                classes,

                probabilities

            )

        }

        predicted_digit = max(

            results,

            key=results.get

        )

        confidence = results[predicted_digit] * 100

        message = (

            f"Model: {selected_model}\n"

            f"Predicted Digit: {predicted_digit}\n"

            f"Confidence: {confidence:.2f}%"

        )

        return results, message

    except ValueError as e:

        return None, str(e)

    except Exception as e:

        print("Prediction Error:", e)

        return None, "Unable to process the image."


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

def predict_upload(file, selected_model):

    if file is None:

        return None, "Please upload an image."

    try:

        with Image.open(file) as image:

            return predict_digit(

                image.copy(),

                selected_model

            )

    except Exception:

        return None, "Invalid or corrupted image."


# =====================================
# 7. Combine both interfaces
# =====================================

draw_interface = gr.Interface(

    fn=predict_digit,

    inputs=[

        gr.Sketchpad(

            type="pil",

            label="Draw a Handwritten Digit"

        ),

        gr.Dropdown(

            choices=["SVC", "CNN"],

            value="CNN",

            label="Select Classification Model"

        )

    ],

    outputs=[

        gr.Label(

            num_top_classes=3,

            label="Top 3 Predictions"

        ),

        gr.Textbox(

            label="Prediction Details"

        )

    ],

    title="Handwritten Digit Recognition",

    description=(

        "Draw a digit from 0 to 9 and select "

        "either the SVC or CNN model."

    ),

    flagging_mode="never"

)


upload_interface = gr.Interface(

    fn=predict_upload,

    inputs=[

        gr.File(

            type="filepath",

            label="Upload Handwritten Digit"

        ),

        gr.Dropdown(

            choices=["SVC", "CNN"],

            value="CNN",

            label="Select Classification Model"

        )

    ],

    outputs=[

        gr.Label(

            num_top_classes=3,

            label="Top 3 Predictions"

        ),

        gr.Textbox(

            label="Prediction Details"

        )

    ],

    title="Image Upload Recognition",

    flagging_mode="never"

)


app = gr.TabbedInterface(

    [draw_interface, upload_interface],

    ["Draw Digit", "Upload Image"],

    title="AI Handwritten Digit Recognition System"

)

# =====================================
# 8. Launch application
# =====================================

if __name__ == "__main__":
    app.launch()
