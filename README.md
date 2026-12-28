# 🔢 Handwritten Digit Recognition using Machine Learning & Deep Learning

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![TensorFlow](https://img.shields.io/badge/TensorFlow-FF6F00?style=for-the-badge&logo=tensorflow&logoColor=white)
![Keras](https://img.shields.io/badge/Keras-D00000?style=for-the-badge&logo=keras&logoColor=white)
![Scikit-learn](https://img.shields.io/badge/Scikit--learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
![Gradio](https://img.shields.io/badge/Gradio-FF7C00?style=for-the-badge&logo=gradio&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-F37626?style=for-the-badge&logo=jupyter&logoColor=white)

![CNN Accuracy](https://img.shields.io/badge/CNN%20Test%20Accuracy-98.87%25-brightgreen)
![Real World Accuracy](https://img.shields.io/badge/CNN%20Real--World%20Accuracy-90%25-brightgreen)
![Models](https://img.shields.io/badge/Models-SVC%20%7C%20CNN-blue)

## 📌 1. Project Overview

An end-to-end handwritten digit recognition system developed using traditional Machine Learning and Deep Learning techniques, capable of recognizing handwritten digits from 0 to 9 through an interactive Gradio web application.

This project was developed over four weeks as part of my **Machine Learning Engineering Internship at SkillMe**.

The project started with basic K-Nearest Neighbours classification, progressed through machine learning model comparison and image preprocessing optimization, and concluded with the development of a Convolutional Neural Network and a dual-model interactive application.

Users can draw handwritten digits or upload images and choose between two trained classification models:

- Support Vector Classifier (SVC)
- Convolutional Neural Network (CNN)

The final CNN achieved **98.87% MNIST test accuracy and 90% real-world handwritten digit recognition accuracy.**

---

## 🏆 2. Project Highlights

| Metric | Result |
|---|---|
| Best Traditional ML Model | Support Vector Classifier |
| Best Overall Model | Convolutional Neural Network |
| SVC Cross-Validation Accuracy | 98.61% |
| Scikit-learn Digits Test Accuracy | 98.61% |
| SVC MNIST Test Accuracy | 96.35% |
| CNN MNIST Test Accuracy | **98.87%** |
| CNN Required Accuracy | 97.00% |
| CNN Accuracy Above Target | 1.87 percentage points |
| Week 3 Optimized Real-World Accuracy | 85.00% |
| Week 4 SVC Real-World Accuracy | 55.00% |
| Week 4 CNN Real-World Accuracy | **90.00%** |
| CNN Real-World Accuracy Advantage | 35 percentage points |
| Relative Real-World Error Reduction | 77.78% |
| Application Framework | Gradio |
| Prediction Output | Top-3 Class Probabilities |
| Model Selection | SVC and CNN |

---

## 🎯 3. Project Objectives

- Understand digital image representation and pixel-based classification.
- Implement supervised machine learning algorithms.
- Compare classification models using cross-validation.
- Analyze feature scaling and classification errors.
- Train machine learning models on the MNIST dataset.
- Develop a Convolutional Neural Network using TensorFlow and Keras.
- Understand convolution, pooling, activation functions and neural network training.
- Analyze training and validation performance.
- Detect potential overfitting using learning curves.
- Develop an interactive handwritten digit recognition application.
- Integrate traditional machine learning and deep learning models into one interface.
- Optimize image preprocessing for real-world handwritten inputs.
- Compare both models using benchmark and real-world evaluation.
- Document an end-to-end machine learning project.

## 🛠️ 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| NumPy | Numerical operations |
| Pandas | Data analysis and result comparison |
| Matplotlib | Data visualization |
| Scikit-learn | Traditional machine learning |
| TensorFlow | Deep learning framework |
| Keras | CNN architecture and training |
| Pillow | Image preprocessing |
| SciPy | Experimental image alignment |
| Joblib | SVC model serialization |
| Gradio | Interactive web application |
| Jupyter Notebook | Model development and experimentation |
| GitHub | Version control and documentation |

## 📊 5. Dataset Information

Two handwritten digit datasets were used during the project.

| Attribute | Scikit-learn Digits | MNIST |
|---|---:|---:|
| Total Images | 1,797 | 70,000 |
| Image Dimensions | 8 × 8 | 28 × 28 |
| Features per Image | 64 | 784 |
| Number of Classes | 10 | 10 |
| Original Pixel Range | 0–16 | 0–255 |
| Target Classes | 0–9 | 0–9 |

The Scikit-learn Digits dataset was used for initial machine learning experimentation, while MNIST was used for higher-resolution image classification, CNN development and application integration.

---

# 📅 WEEK 1 — Machine Learning Fundamentals

## 6. Handwritten Digit Classification using KNN

Week 1 focused on understanding the fundamentals of supervised machine learning and handwritten digit classification using the K-Nearest Neighbours algorithm.

### Project Workflow

1. Import required Python libraries.
2. Load the Scikit-learn Digits dataset.
3. Explore dataset dimensions and target labels.
4. Visualize handwritten digit images.
5. Separate input features and target labels.
6. Perform an 80:20 train-test split.
7. Train a KNN classifier.
8. Compare different K values.
9. Evaluate classification accuracy.
10. Visualize actual and predicted classifications.

### KNN Hyperparameter Comparison

The following K values were evaluated:

- K = 1
- K = 3
- K = 5
- K = 9

### Training and Testing Configuration

| Parameter | Value |
|---|---:|
| Training Samples | 1,437 |
| Testing Samples | 360 |
| Training Percentage | 80% |
| Testing Percentage | 20% |
| Random State | 42 |

### Learning Outcomes

- Supervised machine learning fundamentals.
- Image pixel representation.
- KNN classification.
- Hyperparameter comparison.
- Classification accuracy evaluation.
- Prediction visualization.

---

# 📅 WEEK 2 — Model Comparison and MNIST Classification

## 7. Machine Learning Model Comparison

Four traditional machine learning algorithms were implemented and evaluated using five-fold cross-validation.

### Models Evaluated

- Logistic Regression
- K-Nearest Neighbours
- Support Vector Classifier
- Random Forest

### Cross-Validation Results

| Rank | Model | Mean CV Accuracy |
|---:|---|---:|
| 1 | Support Vector Classifier | **98.61%** |
| 2 | K-Nearest Neighbours | 98.47% |
| 3 | Random Forest | 97.36% |
| 4 | Logistic Regression | 95.34% |

Support Vector Classifier achieved the highest mean cross-validation accuracy and was selected for further evaluation.

## 8. Feature Scaling Analysis

The selected SVC model was evaluated before and after applying StandardScaler using a Scikit-learn Pipeline.

| Configuration | Mean CV Accuracy |
|---|---:|
| SVC Without Scaling | 98.60% |
| SVC With StandardScaler | 97.77% |
| Accuracy Difference | -0.83 percentage points |

### Observation

StandardScaler did not improve performance for this particular dataset and model configuration.

Therefore, the SVC configuration without StandardScaler was selected for further classification tasks.

## 9. Final Digits Model Evaluation

| Evaluation Metric | Result |
|---|---|
| Final Model | SVC |
| Test Accuracy | **98.61%** |
| Test Samples | 360 |
| Correct Predictions | 355 |
| Incorrect Predictions | 5 |
| Most Common Misclassification | Actual 5 → Predicted 6 |

Confusion matrix analysis was performed to identify classification errors.

Similar curved strokes and the low resolution of 8 × 8 images may contribute to confusion between certain handwritten digits.

## 10. MNIST Classification using SVC

The project was extended to the MNIST dataset containing 70,000 handwritten digit images.

### Data Preprocessing

- Converted image pixels into numerical arrays.
- Normalized pixel intensities from 0–255 to 0–1.
- Selected a training subset of 10,000 images.
- Used flattened 784-dimensional feature vectors.
- Evaluated the model on the MNIST test dataset.

### Model Configuration

| Parameter | Value |
|---|---|
| Model | Support Vector Classifier |
| Kernel | RBF |
| Training Samples | 10,000 |
| Testing Samples | 10,000 |
| Image Resolution | 28 × 28 |
| Input Features | 784 |
| Probability Estimation | Enabled |

### MNIST Performance

| Metric | Result |
|---|---:|
| Required Accuracy | 93.00% |
| Achieved Accuracy | **96.35%** |
| Accuracy Above Target | 3.35 percentage points |

The trained model was serialized using Joblib.

```python
import joblib

joblib.dump(mnist_model, "digit_model.joblib")
```

The saved model was reused during application development without requiring retraining.

---

# 📅 WEEK 3 — Interactive Application Development

## 11. Gradio Web Application

Week 3 focused on converting the trained machine learning model into a practical handwritten digit recognition application.

### Application Features

- Interactive handwritten digit drawing canvas.
- Image upload functionality.
- Automatic image preprocessing.
- Recognition of digits from 0 to 9.
- Top-3 predictions with probability scores.
- Prediction status messages.
- Empty input validation.
- Invalid image handling.
- Missing model file handling.
- Reusable pretrained SVC model.

## 12. Image Preprocessing

Real-world handwritten images differ from the MNIST training dataset in terms of image dimensions, backgrounds, stroke thickness and digit positioning.

Image preprocessing was implemented to transform user-generated images into a format compatible with the trained model.

### Required Input Format

| Property | Format |
|---|---|
| Image Dimensions | 28 × 28 |
| Colour Format | Grayscale |
| Background | Black |
| Digit Colour | White |
| Pixel Range | 0–1 |
| SVC Input Shape | (1, 784) |
| CNN Input Shape | (1, 28, 28, 1) |

### Preprocessing Techniques Explored

- Grayscale conversion.
- Background colour detection.
- Colour inversion.
- Image resizing.
- Contrast enhancement.
- Bounding box detection.
- Noise removal.
- Digit cropping.
- Aspect ratio preservation.
- Image padding.
- Geometric centering.
- Centre-of-mass alignment.
- Pixel normalization.

Not all experimental preprocessing techniques were necessarily retained in the final application.

### General Preprocessing Workflow

```mermaid
flowchart TD
    A[Original Image] --> B[Input Validation]
    B --> C[Grayscale Conversion]
    C --> D[Background Detection]
    D --> E[Colour Inversion if Required]
    E --> F[Digit Cropping and Resizing]
    F --> G[Image Centering and Padding]
    G --> H[28 x 28 Image]
    H --> I[Pixel Normalization]
    I --> J[Model Input]
```

## 13. Preprocessing Optimization Results

Three preprocessing configurations were evaluated using real-world handwritten digit inputs.

| Experiment | Correct Predictions | Incorrect Predictions | Accuracy |
|---|---:|---:|---:|
| Initial Preprocessing | 14/20 | 6 | 70% |
| First Advanced Experiment | 9/20 | 11 | 45% |
| Final Optimized Preprocessing | 17/20 | 3 | **85%** |

### Performance Visualization

```mermaid
xychart-beta
    title "Week 3 Preprocessing Accuracy"
    x-axis ["Initial", "First Advanced", "Optimized"]
    y-axis "Accuracy (%)" 0 --> 100
    bar [70, 45, 85]
```

### Experimental Observations

- The initial preprocessing configuration achieved 70% real-world accuracy.
- The first advanced experiment reduced accuracy to 45%.
- Further preprocessing optimization increased observed accuracy to 85%.
- The final experiment achieved a 15-percentage-point improvement over the initial evaluation.
- The observed number of classification errors decreased from six to three.
- More complex preprocessing does not necessarily guarantee better recognition performance.

### Key Learning

Effective machine learning performance depends not only on the classification algorithm but also on the quality and representation of the input data.

Unsuccessful experiments provide valuable information for improving subsequent implementations.

The Week 3 evaluations used small handwriting samples, so the observed improvement should not be interpreted as a statistically established improvement across all handwriting styles.

---

# 📅 WEEK 4 — Deep Learning and CNN Integration

## 14. Convolutional Neural Network Development

Week 4 focused on developing a Convolutional Neural Network using TensorFlow and Keras and comparing its performance with the existing Support Vector Classifier.

Unlike traditional machine learning models that receive flattened image features, CNNs process spatial image representations and automatically learn visual features such as edges, curves, strokes and shapes.

### CNN Dataset Preparation

MNIST was loaded using the Keras dataset API.

```python
from tensorflow import keras

(X_train, y_train), (X_test, y_test) = (
    keras.datasets.mnist.load_data()
)
```

Pixel values were normalized between 0 and 1.

```python
X_train = X_train.astype("float32") / 255.0
X_test = X_test.astype("float32") / 255.0
```

Images were reshaped into the format required by convolutional layers.

```python
X_train = X_train.reshape(-1, 28, 28, 1)
X_test = X_test.reshape(-1, 28, 28, 1)
```

## 15. CNN Architecture

The CNN consists of two convolution and max-pooling blocks, followed by a fully connected classification network.

| Layer | Configuration | Output Shape |
|---|---|---|
| Input | Grayscale Image | 28 × 28 × 1 |
| Conv2D | 32 Filters, 3 × 3, ReLU | 26 × 26 × 32 |
| MaxPooling2D | 2 × 2 | 13 × 13 × 32 |
| Conv2D | 64 Filters, 3 × 3, ReLU | 11 × 11 × 64 |
| MaxPooling2D | 2 × 2 | 5 × 5 × 64 |
| Flatten | Feature Vector | 1,600 |
| Dense | 128 Neurons, ReLU | 128 |
| Dense | 10 Neurons, Softmax | 10 |

### Model Implementation

```python
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import (
    Input,
    Conv2D,
    MaxPooling2D,
    Flatten,
    Dense
)

model = Sequential([
    Input(shape=(28, 28, 1)),

    Conv2D(32, (3, 3), activation="relu"),
    MaxPooling2D((2, 2)),

    Conv2D(64, (3, 3), activation="relu"),
    MaxPooling2D((2, 2)),

    Flatten(),
    Dense(128, activation="relu"),
    Dense(10, activation="softmax")
])
```

### Architecture Visualization

```mermaid
flowchart TD
    A["Input Image: 28 x 28 x 1"]
    A --> B["Conv2D: 32 Filters"]
    B --> C["MaxPooling2D"]
    C --> D["Conv2D: 64 Filters"]
    D --> E["MaxPooling2D"]
    E --> F["Flatten: 1600 Features"]
    F --> G["Dense: 128 Neurons"]
    G --> H["Softmax: 10 Classes"]
    H --> I["Predicted Digit"]
```

### Layer Responsibilities

**Convolutional Layers**

Automatically learn spatial image features such as edges, curves and handwritten digit patterns.

**Max-Pooling Layers**

Reduce feature map dimensions while retaining strong feature responses.

**Flatten Layer**

Converts multidimensional feature maps into a one-dimensional feature vector.

**Dense Layer**

Combines extracted features to learn classification relationships.

**Softmax Output Layer**

Generates probability estimates for the ten digit classes.

## 16. CNN Training Configuration

The CNN was compiled using the Adam optimizer and sparse categorical cross-entropy loss.

```python
model.compile(
    optimizer="adam",
    loss="sparse_categorical_crossentropy",
    metrics=["accuracy"]
)
```

### Training Parameters

| Parameter | Configuration |
|---|---|
| Optimizer | Adam |
| Loss Function | Sparse Categorical Cross-Entropy |
| Hidden Activation | ReLU |
| Output Activation | Softmax |
| Epochs | 5 |
| Batch Size | 64 |
| Validation Split | 10% |
| Effective Training Samples | 54,000 |
| Validation Samples | 6,000 |
| Testing Samples | 10,000 |

### Training Implementation

```python
history = model.fit(
    X_train,
    y_train,
    epochs=5,
    batch_size=64,
    validation_split=0.1
)
```

## 17. Training and Validation Analysis

Training and validation accuracy were monitored across five epochs to understand model learning and generalization.

Training and validation loss curves were also generated to identify potential overfitting.

### Training Accuracy Visualization

The accuracy curves show how the model learns classification patterns over successive training epochs.

### Training Loss Visualization

The loss curves provide information about prediction errors and the optimization process.

A divergence between training and validation performance may indicate overfitting.

## 18. CNN Model Evaluation

The trained CNN was evaluated on the official MNIST test dataset containing 10,000 handwritten digit images.

### Evaluation Results

| Metric | Result |
|---|---:|
| Required Test Accuracy | 97.00% |
| Achieved Test Accuracy | **98.87%** |
| Accuracy Above Target | 1.87 percentage points |
| Test Error Rate | 1.13% |
| Correct Test Predictions | 9,887 |
| Incorrect Test Predictions | 113 |
| Target Status | Achieved |

The CNN successfully exceeded the internship's required test accuracy.

### Evaluation Techniques

- Test accuracy.
- Confusion matrix.
- Classification report.
- Precision, recall and F1-score.
- Misclassified digit visualization.
- Training and validation learning curves.

## 19. SVC vs CNN — MNIST Performance Comparison

Both models were evaluated using MNIST handwritten digit classification.

| Metric | SVC | CNN |
|---|---|---|
| Category | Machine Learning | Deep Learning |
| Input Shape | (1, 784) | (1, 28, 28, 1) |
| Training Samples | 10,000 | 54,000 |
| Feature Representation | Flattened Pixels | Learned Spatial Features |
| Test Accuracy | 96.35% | **98.87%** |
| Test Error Rate | 3.65% | **1.13%** |

### Accuracy Comparison

```mermaid
xychart-beta
    title "SVC vs CNN - MNIST Test Accuracy"
    x-axis ["SVC", "CNN"]
    y-axis "Accuracy (%)" 0 --> 100
    bar [96.35, 98.87]
```

### Observations

- CNN achieved a 2.52-percentage-point higher MNIST test accuracy.
- CNN reduced the benchmark test error rate from 3.65% to 1.13%.
- Convolutional layers allow the CNN to learn spatial relationships within images.
- CNN was selected as the best-performing model in the observed evaluation.

### Comparison Limitation

The CNN was trained using more MNIST images than the SVC.

Therefore, this comparison represents the practical performance of the two implemented models rather than a strictly controlled comparison using identical training dataset sizes.

## 20. Model Saving and Reusability

Both trained models were saved for integration into the Gradio application.

### SVC Model

```python
import joblib

joblib.dump(mnist_model, "digit_model.joblib")
```

### CNN Model

```python
model.save("digit_cnn.keras")
```

### Loading Saved Models

```python
import joblib
from tensorflow import keras

svc_model = joblib.load("digit_model.joblib")

cnn_model = keras.models.load_model(
    "digit_cnn.keras",
    compile=False
)
```

The models are loaded when the application starts and reused for subsequent prediction requests.

---

# 🖥️ FINAL APPLICATION

## 21. Dual-Model Gradio Application

The original Gradio application was upgraded to support both traditional machine learning and deep learning models.

### Final Application Features

- Interactive handwritten digit drawing.
- Image upload recognition.
- SVC and CNN model selection.
- Shared image preprocessing pipeline.
- Automatic model-specific input reshaping.
- Top-3 predicted digit classes.
- Prediction probability scores.
- User-friendly status messages.
- Input validation and error handling.
- Reusable pretrained models.

### Application Architecture

```mermaid
flowchart TD
    A[User Input] --> B[Draw Digit]
    A --> C[Upload Image]

    B --> D[Input Validation]
    C --> D

    D --> E{Valid Image?}

    E -->|No| F[Display Error Message]
    E -->|Yes| G[Image Preprocessing]

    G --> H[Normalized 28 x 28 Image]
    H --> I{Select Model}

    I -->|SVC| J["Reshape: 1 x 784"]
    I -->|CNN| K["Reshape: 1 x 28 x 28 x 1"]

    J --> L[SVC Prediction]
    K --> M[CNN Prediction]

    L --> N[Class Probabilities]
    M --> N

    N --> O[Top 3 Predictions]
    O --> P[Gradio Output]
```

## 22. Model Selection and Prediction

The application provides a dropdown menu that allows users to select their preferred classification model.

```python
gr.Dropdown(
    choices=["SVC", "CNN"],
    value="CNN",
    label="Select Classification Model"
)
```

### SVC Prediction

```python
model_input = processed_image.reshape(1, 784)

probabilities = svc_model.predict_proba(
    model_input
)[0]
```

### CNN Prediction

```python
model_input = processed_image.reshape(
    1, 28, 28, 1
)

probabilities = cnn_model.predict(
    model_input,
    verbose=0
)[0]
```

The application displays the three classes with the highest estimated probabilities.

```python
gr.Label(
    num_top_classes=3,
    label="Top 3 Predictions"
)
```

Prediction probabilities provide additional information about model confidence but do not guarantee prediction correctness.

## 23. Error Handling and Input Validation

The application includes input validation and exception handling to improve usability.

| Error Scenario | Application Response |
|---|---|
| Empty Drawing Canvas | Request a visible handwritten digit |
| No Uploaded Image | Request an image upload |
| Invalid File Format | Display an invalid image message |
| Corrupted Image | Display an image processing error |
| Missing SVC Model | Display an SVC unavailable message |
| Missing CNN Model | Display a CNN unavailable message |
| Unexpected Prediction Error | Display a friendly error message |

---

# 📊 FINAL PERFORMANCE EVALUATION

## 24. Week 4 Real-World Handwritten Digit Testing

Both models were evaluated using 20 handwritten digit inputs, covering digits 0 through 9 twice.

The purpose of this evaluation was to compare the practical recognition performance of the SVC and CNN models on user-generated handwriting.

### Complete Digit-Wise Results

| Actual Digit | SVC Attempt 1 | SVC Attempt 2 | CNN Attempt 1 | CNN Attempt 2 |
|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 | 0 |
| 1 | 8 | 1 | 1 | 1 |
| 2 | 2 | 2 | 2 | 2 |
| 3 | 3 | 5 | 3 | 3 |
| 4 | 4 | 4 | 4 | 4 |
| 5 | 3 | 5 | 5 | 5 |
| 6 | 5 | 2 | 6 | 6 |
| 7 | 2 | 2 | 2 | 7 |
| 8 | 8 | 8 | 8 | 8 |
| 9 | 3 | 3 | 3 | 9 |

### Digit-Wise Correct Predictions

| Digit | SVC Correct | CNN Correct |
|---:|---:|---:|
| 0 | 2/2 | 2/2 |
| 1 | 1/2 | 2/2 |
| 2 | 2/2 | 2/2 |
| 3 | 1/2 | 2/2 |
| 4 | 2/2 | 2/2 |
| 5 | 1/2 | 2/2 |
| 6 | 0/2 | 2/2 |
| 7 | 0/2 | 1/2 |
| 8 | 2/2 | 2/2 |
| 9 | 0/2 | 1/2 |
| **Total** | **11/20** | **18/20** |

### Real-World Accuracy Results

| Evaluation Metric | SVC | CNN |
|---|---:|---:|
| Total Samples | 20 | 20 |
| Correct Predictions | 11 | **18** |
| Incorrect Predictions | 9 | **2** |
| Real-World Accuracy | 55% | **90%** |
| Error Rate | 45% | **10%** |

### Accuracy Calculation

```python
total_samples = 20

svc_correct = 11
cnn_correct = 18

svc_accuracy = svc_correct / total_samples * 100
cnn_accuracy = cnn_correct / total_samples * 100

print(f"SVC Accuracy: {svc_accuracy:.2f}%")
print(f"CNN Accuracy: {cnn_accuracy:.2f}%")
```

Output:

```text
SVC Accuracy: 55.00%
CNN Accuracy: 90.00%
```

## 25. Real-World Misclassification Analysis

### SVC Misclassifications

| Actual Digit | Predicted Digit | Occurrences |
|---:|---:|---:|
| 1 | 8 | 1 |
| 3 | 5 | 1 |
| 5 | 3 | 1 |
| 6 | 5 | 1 |
| 6 | 2 | 1 |
| 7 | 2 | 2 |
| 9 | 3 | 2 |

The SVC struggled particularly with handwritten representations of digits 6, 7 and 9.

### CNN Misclassifications

| Actual Digit | Predicted Digit | Occurrences |
|---:|---:|---:|
| 7 | 2 | 1 |
| 9 | 3 | 1 |

The CNN correctly classified all ten handwritten digits in the second testing round.

### Observations

- CNN correctly recognized seven more handwritten inputs than SVC.
- CNN achieved higher observed recognition accuracy across the tested handwriting samples.
- CNN successfully classified both representations of digit 6, which SVC failed to recognize.
- CNN reduced the number of incorrect predictions from nine to two.
- Similar handwritten shapes remain a challenge for both classification models.

## 26. Final Model Performance Comparison

| Evaluation Metric | SVC | CNN |
|---|---:|---:|
| MNIST Test Accuracy | 96.35% | **98.87%** |
| Week 4 Real-World Accuracy | 55.00% | **90.00%** |
| Correct Real-World Predictions | 11/20 | **18/20** |
| Incorrect Real-World Predictions | 9 | **2** |
| Real-World Error Rate | 45% | **10%** |

### Performance Visualization

```mermaid
xychart-beta
    title "Final SVC vs CNN Performance"
    x-axis ["SVC MNIST", "CNN MNIST", "SVC Real World", "CNN Real World"]
    y-axis "Accuracy (%)" 0 --> 100
    bar [96.35, 98.87, 55, 90]
```

### Performance Improvements

| Improvement Metric | Result |
|---|---:|
| MNIST Accuracy Advantage | +2.52 percentage points |
| Real-World Accuracy Advantage | +35 percentage points |
| Relative Real-World Accuracy Increase | 63.64% |
| Relative Real-World Error Reduction | 77.78% |
| Additional Correct Predictions | 7 |

### Best Performing Model

**Convolutional Neural Network (CNN)**

The CNN achieved the highest observed accuracy on both the MNIST test dataset and the Week 4 real-world handwriting evaluation.

## 27. Complete Project Performance Journey

| Week | Evaluation | Accuracy |
|---|---|---:|
| Week 2 | SVC Cross-Validation | 98.61% |
| Week 2 | SVC Digits Test | 98.61% |
| Week 2 | SVC MNIST Test | 96.35% |
| Week 3 | Initial Preprocessing | 70.00% |
| Week 3 | First Advanced Preprocessing | 45.00% |
| Week 3 | Optimized Preprocessing | 85.00% |
| Week 4 | CNN MNIST Test | **98.87%** |
| Week 4 | SVC Real-World Test | 55.00% |
| Week 4 | CNN Real-World Test | **90.00%** |

### Important Evaluation Note

The Week 3 SVC real-world accuracy of 85% and Week 4 SVC accuracy of 55% represent separate evaluation sessions.

Handwriting styles, input samples and digit positioning may influence recognition performance.

The Week 4 results provide the direct comparison between the two models. The small sample size limits the extent to which these results can be generalized.

---

# 📷 APPLICATION SCREENSHOTS AND DEMONSTRATION

## 28. Project Visualizations

### Week 3 — Preprocessing Optimization

![Preprocessing Accuracy Comparison](screenshots/preprocessing_accuracy_comparison.png)

### Week 4 — CNN Training and Validation Accuracy

![CNN Training Accuracy](screenshots/cnn_training_accuracy.png)

### CNN Training and Validation Loss

![CNN Training Loss](screenshots/cnn_training_loss.png)

### CNN Confusion Matrix

![CNN Confusion Matrix](screenshots/cnn_confusion_matrix.png)

### SVC vs CNN Test Accuracy

![Model Test Accuracy Comparison](screenshots/svc_vs_cnn_accuracy.png)

### Final Model Performance Comparison

![Final Model Comparison](screenshots/final_model_comparison.png)

## 29. Application Screenshots

### Handwritten Digit Recognition using SVC

![SVC Application](screenshots/svc_application.png)

### Handwritten Digit Recognition using CNN

![CNN Application](screenshots/cnn_application.png)

### Image Upload Recognition

![Image Upload Interface](screenshots/upload_interface.png)

### Image Preprocessing

![Image Preprocessing Comparison](screenshots/preprocessing_comparison.png)

## 30. Demo Video

The project demonstration covers:

- Interactive handwritten digit drawing.
- SVC model predictions.
- CNN model predictions.
- Switching between classification models.
- Image upload recognition.
- Final performance comparison.

**Demo Video:** [Add final demo video link here]

---

# 🚀 INSTALLATION AND USAGE

## 31. Installation and Setup

### Prerequisites

- Python environment compatible with TensorFlow and Scikit-learn.
- Git.
- Required Python libraries.
- Saved SVC and CNN models.

### Step 1: Clone the Repository

```bash
git clone https://github.com/Samarthpatil75/Week1-Handwritten-Digit-Classification.git
```

### Step 2: Navigate to the Project Directory

```bash
cd Week1-Handwritten-Digit-Classification
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

For Linux or macOS:

```bash
source venv/bin/activate
```

### Step 4: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

Alternatively, install the required libraries manually:

```bash
python -m pip install numpy pandas matplotlib scikit-learn tensorflow joblib gradio pillow scipy jupyter
```

### Step 5: Verify Model Files

Ensure that the following files are available in the same directory as `app.py`:

```text
digit_model.joblib
digit_cnn.keras
```

If the saved models are unavailable, execute the corresponding training notebooks to generate them.

### Step 6: Run the Application

```bash
python app.py
```

Open the local URL displayed in the terminal:

```text
http://127.0.0.1:7860
```

### Step 7: Use the Application

1. Select the Draw Digit or Upload Image tab.
2. Draw or upload a single handwritten digit.
3. Select SVC or CNN from the dropdown menu.
4. Click Submit.
5. View the top-three predicted digit classes.
6. Switch between models to compare their predictions.

## 32. Project Dependencies

```text
numpy
pandas
matplotlib
scikit-learn
tensorflow
joblib
gradio
pillow
scipy
jupyter
```

Dependencies are managed through `requirements.txt`.

For reliable model loading and reproducibility, use library versions compatible with the original training environment, particularly TensorFlow, Scikit-learn and Joblib.

Only load serialized model files from trusted sources.

## 33. Project Structure

```text
Week1-Handwritten-Digit-Classification/
│
├── Week1_Handwritten_Digit_Classification.ipynb
├── Week2_Model_Comparison_MNIST.ipynb
├── Week3_Preprocessing_Test.ipynb
├── Week4_CNN_Model_Comparison.ipynb
│
├── app.py
├── digit_model.joblib
├── digit_cnn.keras
├── requirements.txt
│
├── screenshots/
│   ├── drawing_interface.png
│   ├── prediction_result.png
│   ├── upload_interface.png
│   ├── preprocessing_comparison.png
│   ├── preprocessing_accuracy_comparison.png
│   ├── cnn_training_accuracy.png
│   ├── cnn_training_loss.png
│   ├── cnn_confusion_matrix.png
│   ├── cnn_misclassified_digits.png
│   ├── svc_vs_cnn_accuracy.png
│   ├── final_model_comparison.png
│   ├── svc_application.png
│   └── cnn_application.png
│
└── README.md
```

### File Description

| File | Description |
|---|---|
| Week 1 Notebook | Initial KNN classification |
| Week 2 Notebook | Model comparison and MNIST classification |
| Week 3 Notebook | Image preprocessing and application testing |
| Week 4 Notebook | CNN development and final model comparison |
| app.py | Dual-model Gradio application |
| digit_model.joblib | Trained SVC model |
| digit_cnn.keras | Trained CNN model |
| requirements.txt | Python dependencies |
| screenshots/ | Project charts and application screenshots |
| README.md | Complete project documentation |

---

# 🎓 LEARNING OUTCOMES AND FUTURE SCOPE

## 34. Learning Outcomes

### Machine Learning

- Supervised classification.
- K-Nearest Neighbours.
- Logistic Regression.
- Support Vector Machines.
- Random Forest.
- Hyperparameter comparison.
- Cross-validation.
- Feature scaling.
- Confusion matrix analysis.
- Model selection.
- Model serialization.

### Deep Learning

- Artificial neural network fundamentals.
- Convolutional Neural Networks.
- Convolution and feature extraction.
- Max-pooling operations.
- Dense neural network layers.
- ReLU and Softmax activation functions.
- Adam optimization.
- Sparse categorical cross-entropy.
- Epochs and batch sizes.
- Training and validation analysis.
- Overfitting identification.
- Keras model serialization.

### Image Processing

- Grayscale conversion.
- Image normalization.
- Background detection.
- Colour inversion.
- Bounding box detection.
- Image cropping and resizing.
- Aspect ratio preservation.
- Image centering.
- Experimental noise removal.
- Input representation optimization.

### Application Development

- Gradio interface development.
- Machine learning model integration.
- Deep learning model integration.
- Dynamic model selection.
- Drawing and upload functionality.
- Probability visualization.
- Error handling.
- Dependency management.

### Experimental Analysis

- Benchmark model evaluation.
- Real-world model evaluation.
- Preprocessing experimentation.
- Model performance comparison.
- Misclassification analysis.
- Understanding unsuccessful experiments.
- Measuring accuracy improvements.
- Recognizing evaluation limitations.

## 35. Current Limitations

- The application recognizes a single handwritten digit at a time.
- The SVC and CNN were trained using different training dataset sizes.
- Real-world testing was conducted using only 20 handwritten samples per model.
- Different handwriting styles may influence prediction accuracy.
- Complex backgrounds and poor lighting may affect uploaded images.
- Prediction probabilities do not guarantee classification correctness.
- The CNN still misclassified two real-world handwritten samples.
- The application is designed for local execution unless separately deployed.

## 36. Future Improvements

- Train both models using identical dataset sizes for controlled comparison.
- Evaluate both models using a larger fixed handwriting dataset.
- Implement image augmentation.
- Experiment with rotation, translation and scaling.
- Optimize CNN architecture and hyperparameters.
- Explore Dropout and regularization techniques.
- Improve recognition of difficult handwritten digits.
- Implement multiple-digit recognition.
- Add Fashion-MNIST clothing classification.
- Add prediction history and analytics.
- Measure inference latency and computational efficiency.
- Deploy the application using Hugging Face Spaces.
- Develop a FastAPI backend for model inference.
- Develop a customized React frontend.
- Explore model monitoring and MLOps practices.

## 37. Internship Progress

| Week | Task | Implementation Status |
|---|---|---|
| Week 1 | Handwritten Digit Classification using KNN | Completed |
| Week 2 | Model Comparison and MNIST Classification | Completed |
| Week 3 | Interactive Gradio Application | Completed |
| Week 3 Stretch Goal | Image Preprocessing Optimization | Evaluated |
| Week 4 | CNN Development and Model Evaluation | Completed |
| Week 4 | Dual-Model Application and Real-World Testing | Implemented and Evaluated |

### Major Achievements

- Achieved 98.61% accuracy on the Scikit-learn Digits dataset.
- Achieved 96.35% MNIST test accuracy using SVC.
- Improved Week 3 observed real-world accuracy from 70% to 85% through preprocessing experimentation.
- Developed a CNN using TensorFlow and Keras.
- Achieved 98.87% CNN MNIST test accuracy.
- Exceeded the required CNN accuracy target.
- Integrated SVC and CNN into one interactive application.
- Achieved 90% CNN real-world handwritten digit recognition accuracy.
- Observed a 35-percentage-point real-world accuracy advantage over SVC in Week 4.
- Reduced observed real-world classification errors by 77.78% compared with SVC.

## 38. Conclusion

This project demonstrates the complete development lifecycle of an end-to-end handwritten digit recognition system using Machine Learning, Deep Learning and interactive application development.

The project began with basic KNN classification and progressed through traditional machine learning model comparison, cross-validation, feature scaling and MNIST classification.

Support Vector Classifier achieved 96.35% MNIST test accuracy and was integrated into an interactive Gradio application.

Image preprocessing experiments demonstrated the importance of input representation, with Week 3 observed real-world accuracy increasing from 70% to 85% after further optimization.

During Week 4, a Convolutional Neural Network was developed using TensorFlow and Keras. The CNN achieved **98.87% MNIST test accuracy**, exceeding the required 97% accuracy target.

In the final real-world evaluation, the CNN achieved **90% accuracy**, compared with 55% for the SVC model. This represents an observed 35-percentage-point accuracy advantage and a 77.78% relative reduction in classification errors.

Both models were integrated into a single Gradio application, allowing users to switch between traditional machine learning and deep learning approaches.

This project strengthened my practical understanding of machine learning, deep learning, image preprocessing, experimental analysis, model evaluation and end-to-end AI application development.

---

## 👨‍💻 Author

**Samarth Patil**

Machine Learning Engineering Intern — SkillMe

Artificial Intelligence & Data Science Engineering Student

- GitHub: [@Samarthpatil75](https://github.com/Samarthpatil75)
- Repository: [Handwritten Digit Recognition](https://github.com/Samarthpatil75/Week1-Handwritten-Digit-Classification)

---

## ⭐ Support

If you found this project interesting or helpful, consider giving the repository a star.

**Learning by Building | Artificial Intelligence | Machine Learning | Deep Learning | Data Science**
