# 🔢 Handwritten Digit Recognition using Machine Learning

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Scikit-learn](https://img.shields.io/badge/Scikit--learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
![Gradio](https://img.shields.io/badge/Gradio-FF7C00?style=for-the-badge&logo=gradio&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-F37626?style=for-the-badge&logo=jupyter&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)

## 📌 1. Project Overview

This project focuses on developing an end-to-end Handwritten Digit Recognition System using Machine Learning to recognize handwritten digits from 0 to 9.

The project was developed as part of my **Machine Learning Engineering Internship at SkillMe**.

The project demonstrates the complete machine learning workflow, from data exploration and model training to model evaluation, image preprocessing, interactive web application development and performance optimization.

- **Week 1:** Handwritten digit classification using K-Nearest Neighbours.
- **Week 2:** Machine learning model comparison, cross-validation, feature scaling and MNIST classification.
- **Week 3:** Interactive Gradio web application development, real-world handwritten digit recognition and image preprocessing optimization.

The selected Support Vector Classifier achieved **98.61% accuracy on the Scikit-learn Digits dataset, 96.35% accuracy on the MNIST dataset and 85% accuracy in the final real-world handwriting evaluation.**

---

## 🏆 2. Project Highlights

| Metric | Result |
|---|---|
| Best Performing Model | Support Vector Classifier |
| Five-Fold Cross-Validation Accuracy | 98.61% |
| Digits Test Accuracy | 98.61% |
| MNIST Test Accuracy | 96.35% |
| MNIST Training Samples | 10,000 |
| Initial Real-World Accuracy | 70.00% |
| Final Real-World Accuracy | **85.00%** |
| Accuracy Improvement | +15 percentage points |
| Relative Error Reduction | 50.00% |
| Web Application Framework | Gradio |
| Prediction Output | Top-3 Digits with Probabilities |
| Model Serialization | Joblib |

---

## 🎯 3. Project Objectives

- Understand digital image representation using pixel values.
- Explore and visualize handwritten digit datasets.
- Implement supervised machine learning classification algorithms.
- Compare different K values in KNN.
- Perform fair model comparison using 5-fold cross-validation.
- Analyze the impact of feature scaling.
- Evaluate classification performance using confusion matrices.
- Identify and analyze misclassified digits.
- Train a classification model on the MNIST dataset.
- Save and reload trained models using Joblib.
- Develop an interactive machine learning web application.
- Process real-world handwritten digit images.
- Display prediction probabilities.
- Implement input validation and error handling.
- Evaluate real-world model performance.
- Improve recognition accuracy through iterative image preprocessing experiments.

## 🛠️ 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| NumPy | Numerical operations |
| Pandas | Data manipulation and analysis |
| Matplotlib | Data visualization |
| Scikit-learn | Machine learning and evaluation |
| Joblib | Model serialization |
| Gradio | Interactive web application development |
| Pillow (PIL) | Image processing and transformation |
| SciPy | Experimental image alignment and preprocessing |
| Jupyter Notebook | Model development and experimentation |
| GitHub | Version control and project hosting |

## 📊 5. Dataset Information

Two handwritten digit datasets were used during this project.

| Attribute | Scikit-learn Digits | MNIST |
|---|---:|---:|
| Total Images | 1,797 | 70,000 |
| Image Dimensions | 8 × 8 | 28 × 28 |
| Features per Image | 64 | 784 |
| Number of Classes | 10 | 10 |
| Original Pixel Range | 0–16 | 0–255 |
| Target Classes | 0–9 | 0–9 |

The Scikit-learn Digits dataset was used for initial model development and comparison, while MNIST was used to evaluate classification performance on higher-resolution images and develop the final recognition application.

---

## 📅 6. Week 1 – Handwritten Digit Classification using KNN

Week 1 focused on understanding the fundamentals of machine learning and implementing a handwritten digit classification system using the K-Nearest Neighbours algorithm.

### Project Workflow

1. Import required Python libraries.
2. Load the Scikit-learn Digits dataset.
3. Explore dataset dimensions and target labels.
4. Visualize handwritten digit images.
5. Separate input features and target labels.
6. Perform an 80:20 train-test split.
7. Train a K-Nearest Neighbours classifier.
8. Evaluate classification accuracy.
9. Compare different K values.
10. Visualize actual and predicted classifications.

### K-Nearest Neighbours (KNN)

KNN is a supervised machine learning algorithm that classifies new observations based on the majority class of their nearest neighbours.

The following K values were evaluated:

- K = 1
- K = 3
- K = 5
- K = 9

### Training and Testing Configuration

| Parameter | Value |
|---|---:|
| Training Data | 80% |
| Testing Data | 20% |
| Training Samples | 1,437 |
| Testing Samples | 360 |
| Random State | 42 |

### Week 1 Learning Outcomes

- Understanding supervised machine learning.
- Understanding image pixel representation.
- Implementing KNN classification.
- Comparing different hyperparameter values.
- Evaluating classification accuracy.
- Visualizing model predictions.

---

## 📅 7. Week 2 – Model Comparison and MNIST Classification

Week 2 focused on improving the model evaluation process, comparing multiple classification algorithms and extending the project to the MNIST dataset.

### Machine Learning Algorithms

Four classification algorithms were implemented and compared.

**Logistic Regression**

A classification algorithm that estimates class probabilities and learns decision boundaries between different classes.

**K-Nearest Neighbours**

A distance-based algorithm that classifies observations using their nearest neighbours.

**Support Vector Classifier (SVC)**

A classification algorithm that identifies optimal decision boundaries. The RBF kernel allows it to capture nonlinear relationships in image data.

**Random Forest**

An ensemble learning algorithm that combines multiple decision trees to improve classification performance.

## 📈 8. Five-Fold Cross-Validation Results

All four classification models were evaluated using 5-fold cross-validation on the training dataset.

| Rank | Model | Mean CV Accuracy |
|---:|---|---:|
| 1 | Support Vector Classifier | **98.61%** |
| 2 | K-Nearest Neighbours | 98.47% |
| 3 | Random Forest | 97.36% |
| 4 | Logistic Regression | 95.34% |

### Best Performing Model

**Support Vector Classifier (SVC)**

SVC achieved the highest mean cross-validation accuracy of 98.61% and was selected for further evaluation.

Cross-validation was used to select the final model without using the Week 2 test results for model selection.

## ⚖️ 9. Feature Scaling Analysis

The selected SVC model was evaluated before and after applying StandardScaler through a Scikit-learn Pipeline.

| Configuration | Mean CV Accuracy |
|---|---:|
| SVC Without Scaling | 98.60% |
| SVC With StandardScaler | 97.77% |
| Difference | -0.83 percentage points |

### Observation

Applying StandardScaler decreased cross-validation accuracy by 0.83 percentage points.

Although feature scaling is generally beneficial for distance-based and margin-based algorithms, it did not improve performance for this particular dataset and model configuration.

Therefore, the SVC model without StandardScaler was selected as the final classifier.

## 📉 10. Final Model Evaluation

The selected SVC model was trained on the complete Digits training dataset and evaluated on the test dataset.

| Evaluation Metric | Result |
|---|---:|
| Final Model | SVC |
| Digits Test Accuracy | **98.61%** |
| StandardScaler Applied | No |
| Test Samples | 360 |
| Correct Predictions | 355 |
| Incorrect Predictions | 5 |
| Most Common Misclassification | Actual 5 → Predicted 6 |

### Confusion Matrix Analysis

A confusion matrix was generated to identify correct and incorrect classifications across all ten digit classes.

The most common misclassification identified was the handwritten digit 5 being incorrectly predicted as 6.

### Misclassification Analysis

Similar curved strokes and variations in handwriting may make certain representations of digits 5 and 6 difficult to distinguish.

The low resolution of the original 8 × 8 images may also contribute to the loss of distinguishing visual features.

## 🧠 11. MNIST Classification

The project was extended to the MNIST dataset containing 70,000 handwritten digit images.

### Data Preprocessing

- Converted pixel values into numerical arrays.
- Normalized pixel intensities by dividing them by 255.
- Converted the pixel range from 0–255 to 0–1.
- Selected a stratified training subset of 10,000 images.
- Preserved the original MNIST test dataset for evaluation.

### MNIST Model Configuration

| Parameter | Value |
|---|---|
| Classification Algorithm | SVC |
| Kernel | RBF |
| Training Images | 10,000 |
| Testing Images | 10,000 |
| Image Resolution | 28 × 28 |
| Input Features | 784 |
| Probability Estimation | Enabled |

### MNIST Performance

| Metric | Result |
|---|---:|
| Required Accuracy | 93.00% |
| Achieved Accuracy | **96.35%** |
| Accuracy Above Target | 3.35 percentage points |
| Target Status | Achieved |

The SVC model successfully exceeded the minimum accuracy requirement while using only 10,000 MNIST training images.

## 💾 12. Model Saving and Reusability

The trained MNIST classification model was saved using Joblib.

```python
import joblib

joblib.dump(mnist_model, "digit_model.joblib")
```

The saved model can be loaded without retraining:

```python
import joblib

model = joblib.load("digit_model.joblib")
```

To make predictions on a new 28 × 28 grayscale image containing pixel values between 0 and 255:

```python
image = image.reshape(1, 784).astype("float32") / 255.0

prediction = model.predict(image)

print("Predicted Digit:", prediction[0])
```

Prediction probabilities can also be obtained using:

```python
probabilities = model.predict_proba(image)

print("Highest Class Probability:", probabilities.max() * 100)
```

The input image should have the same pixel representation and normalization as the training dataset.

The saved MNIST model is reused in Week 3 for interactive handwritten digit recognition.

---

## 📅 13. Week 3 – Handwritten Digit Recognition Web Application

Week 3 focused on transforming the trained machine learning model into a practical and interactive web application using Gradio.

The application allows users to draw handwritten digits directly on a digital canvas or upload an existing handwritten digit image.

The input image is processed into the format expected by the trained SVC model, and the application displays the three most probable digit classifications.

### Application Features

- Interactive handwritten digit drawing canvas.
- Handwritten digit image upload functionality.
- Automatic image preprocessing.
- Recognition of digits from 0 to 9.
- Top-3 predictions with probability scores.
- User-friendly prediction status messages.
- Empty canvas detection.
- Invalid image file detection.
- Missing model file handling.
- Reusable pretrained machine learning model.
- Real-world handwriting performance evaluation.
- Iterative preprocessing optimization.

## 🏗️ 14. Application Architecture

The application consists of five major components.

| Component | Responsibility |
|---|---|
| User Interface | Accept handwritten drawings and uploaded images |
| Image Preprocessing | Transform images into MNIST-compatible inputs |
| Prediction Engine | Generate predictions using the trained SVC model |
| Probability Estimation | Calculate class probabilities |
| Output Interface | Display predictions and status messages |

### Application Workflow

```mermaid
flowchart TD
    A[User Input] --> B[Draw Digit]
    A --> C[Upload Image]
    B --> D[Input Validation]
    C --> D
    D --> E{Valid Input?}
    E -->|No| F[Display Error Message]
    E -->|Yes| G[Image Preprocessing]
    G --> H[784 Normalized Features]
    H --> I[Pretrained SVC Model]
    I --> J[Probability Estimation]
    J --> K[Top 3 Predictions]
    K --> L[Display Results]
```

The trained model is loaded once when the application starts, avoiding unnecessary model loading during each prediction request.

## 🖼️ 15. Image Preprocessing Pipeline

Real-world handwritten images may have different dimensions, backgrounds, orientations, stroke thicknesses and lighting conditions.

Therefore, input images must be transformed into a consistent format before being passed to the machine learning model.

### Required Input Format

| Property | Required Format |
|---|---|
| Image Dimensions | 28 × 28 |
| Colour Format | Grayscale |
| Background Colour | Black |
| Digit Colour | White |
| Pixel Range | 0–1 |
| Number of Features | 784 |
| Model Input Shape | (1, 784) |

### Basic Preprocessing Workflow

1. Validate the input image.
2. Extract the composite image from the Gradio sketchpad.
3. Handle transparent backgrounds.
4. Convert the image to grayscale.
5. Detect the background colour.
6. Invert colours when necessary.
7. Detect empty or invalid images.
8. Resize the image to 28 × 28 pixels.
9. Normalize pixel intensities between 0 and 1.
10. Flatten the image into 784 numerical features.

The initial preprocessing configuration achieved 70% accuracy during real-world handwritten digit testing.

## 🔬 16. Advanced Image Preprocessing and Optimization

Initial real-world testing revealed a considerable difference between MNIST test accuracy and real-world handwritten digit recognition accuracy.

Multiple preprocessing techniques were explored to make user-generated handwritten digits more similar to the original MNIST training images.

### Preprocessing Techniques Explored

**Contrast Enhancement**

Improves the distinction between the handwritten digit and its background.

**Background Noise Removal**

Removes low-intensity pixels that may interfere with digit recognition.

**Bounding Box Detection**

Identifies the boundaries of the handwritten digit.

**Image Cropping**

Removes unnecessary empty space surrounding the digit.

**Aspect Ratio Preservation**

Resizes the digit without unnecessarily stretching or distorting its original shape.

**MNIST-Style Padding**

Places the resized digit inside a 28 × 28 black canvas.

**Centre-of-Mass Alignment**

Uses the weighted centre of the digit to align it towards the centre of the image.

**Normalization and Flattening**

Converts pixel intensities to the range of 0–1 and transforms the image into a numerical array of shape (1, 784).

### Experimental Preprocessing Workflow

```mermaid
flowchart TD
    A[Original Image] --> B[Grayscale Conversion]
    B --> C[Background Detection]
    C --> D[Colour Inversion if Required]
    D --> E[Bounding Box Detection]
    E --> F[Crop Digit]
    F --> G[Resize with Aspect Ratio]
    G --> H[28 x 28 Canvas]
    H --> I[Digit Centering]
    I --> J[Pixel Normalization]
    J --> K[Flatten to 784 Features]
    K --> L[Model Prediction]
```

### Iterative Optimization

The first advanced preprocessing experiment reduced real-world accuracy from 70% to 45%.

This demonstrated that applying additional image transformations does not necessarily improve classification performance.

Following further preprocessing optimization and experimentation, the final configuration achieved **85% real-world accuracy**.

The optimization focused on improving the input representation rather than retraining the original SVC model.

## 🎨 17. Gradio Web Interface

The application provides two separate input methods.

### Draw Digit

Users can draw a single handwritten digit directly on the interactive canvas.

The application processes the drawing and generates the top three predicted digits with their respective probability scores.

### Upload Image

Users can upload an existing image containing a handwritten digit.

The uploaded image is validated and processed using the preprocessing pipeline before prediction.

### Prediction Probabilities

The application uses the SVC model's `predict_proba()` method to generate probability estimates for all ten digit classes.

```python
probabilities = model.predict_proba(processed_image)[0]

results = {
    str(digit): float(probability)
    for digit, probability in zip(
        model.classes_,
        probabilities
    )
}
```

The Gradio Label component displays the three classes with the highest estimated probabilities.

```python
gr.Label(
    num_top_classes=3,
    label="Top 3 Predictions"
)
```

These probability estimates provide additional information about model confidence but do not guarantee prediction correctness.

## 🛡️ 18. Error Handling and Input Validation

The application includes error-handling mechanisms to improve reliability and prevent invalid user inputs from crashing the prediction process.

| Error Scenario | Application Response |
|---|---|
| Empty Drawing Canvas | Request the user to draw a visible digit |
| No Uploaded Image | Request the user to upload an image |
| Invalid File Format | Display an invalid image message |
| Corrupted Image | Display an image processing error |
| Missing Model File | Display a model unavailable message |
| Unexpected Prediction Error | Display a friendly error message |

Python exception-handling mechanisms are used to manage unexpected errors and improve the overall user experience.

## 📊 19. Real-World Accuracy Evaluation

The handwritten digit recognition application was evaluated using 20 manually drawn handwritten digits to assess its performance on real-world user-generated inputs.

### Initial Real-World Testing Results

| Metric | Result |
|---|---:|
| Total Handwritten Samples | 20 |
| Correct Predictions | 14 |
| Incorrect Predictions | 6 |
| Real-World Accuracy | 70.00% |

### Initial Digit-Wise Performance

| Actual Digit | Attempt 1 | Attempt 2 | Correct Predictions |
|---:|---:|---:|---:|
| 0 | 0 | 0 | 2/2 |
| 1 | 1 | 1 | 2/2 |
| 2 | 2 | 2 | 2/2 |
| 3 | 3 | 3 | 2/2 |
| 4 | 4 | 4 | 2/2 |
| 5 | 5 | 5 | 2/2 |
| 6 | 6 | 6 | 2/2 |
| 7 | 3 | 3 | 0/2 |
| 8 | 4 | 9 | 0/2 |
| 9 | 3 | 3 | 0/2 |

### Initial Observations

- Digits 0 through 6 were correctly classified in both attempts.
- Digits 7, 8 and 9 were incorrectly classified in both attempts.
- Variations in handwriting, digit positioning, stroke thickness and image proportions may contribute to incorrect predictions.
- Real-world accuracy was lower than MNIST test accuracy, potentially due to differences between training data and user-generated images.

### Final Real-World Testing Results

Following further image preprocessing optimization, the application was evaluated again.

| Evaluation Metric | Initial Preprocessing | Optimized Preprocessing |
|---|---:|---:|
| Total Samples | 20 | 20 |
| Correct Predictions | 14 | 17 |
| Incorrect Predictions | 6 | 3 |
| Real-World Accuracy | 70.00% | **85.00%** |
| Error Rate | 30.00% | 15.00% |

### Final Accuracy Calculation

```python
correct_predictions = 17
total_predictions = 20

accuracy = (
    correct_predictions / total_predictions
) * 100

print(f"Real-World Accuracy: {accuracy:.2f}%")
```

Output:

```text
Real-World Accuracy: 85.00%
```

### Final Observations

- The optimized preprocessing configuration correctly classified 17 out of 20 handwritten digits.
- Observed real-world recognition accuracy increased from 70% to 85%.
- The number of incorrect predictions decreased from 6 to 3.
- The observed classification error rate decreased by 50% relative to the initial evaluation.
- The improvement was achieved without retraining the original SVC model.
- Further evaluation on a larger collection of handwritten images is required to establish generalization performance.

## 📈 20. Preprocessing Optimization and Performance Comparison

Multiple image preprocessing configurations were evaluated to improve real-world handwritten digit recognition accuracy.

### Experimental Results

| Experiment | Correct Predictions | Incorrect Predictions | Accuracy |
|---|---:|---:|---:|
| Initial Preprocessing | 14/20 | 6 | 70.00% |
| First Advanced Preprocessing Experiment | 9/20 | 11 | 45.00% |
| Final Optimized Preprocessing | 17/20 | 3 | **85.00%** |

### Performance Visualization

```mermaid
xychart-beta
    title "Real-World Preprocessing Accuracy Comparison"
    x-axis ["Initial", "First Advanced", "Optimized"]
    y-axis "Accuracy (%)" 0 --> 100
    bar [70, 45, 85]
```

### Overall Model Performance

| Evaluation | Accuracy |
|---|---:|
| Scikit-learn Digits Test Accuracy | 98.61% |
| MNIST Test Accuracy | 96.35% |
| Initial Real-World Accuracy | 70.00% |
| First Advanced Preprocessing Accuracy | 45.00% |
| Final Real-World Accuracy | **85.00%** |

### Performance Improvements

| Improvement Metric | Result |
|---|---:|
| Absolute Accuracy Improvement | +15 percentage points |
| Relative Accuracy Improvement | 21.43% |
| Relative Reduction in Misclassifications | 50.00% |
| Additional Correct Predictions | 3 |
| Improvement Over First Advanced Experiment | +40 percentage points |

### Experimental Analysis

The initial preprocessing configuration achieved 70% real-world recognition accuracy.

The first advanced preprocessing experiment reduced accuracy to 45%, suggesting that additional image transformations do not necessarily improve classification performance.

Possible reasons include changes in stroke thickness, pixel intensity distribution, digit proportions and the removal of useful visual information.

Following further preprocessing optimization, the application achieved 85% real-world accuracy, correctly classifying 17 out of 20 handwritten digits.

### Key Learnings

- More complex preprocessing does not always produce better results.
- Excessive image transformations may negatively affect important visual features.
- Preprocessing techniques should be evaluated experimentally.
- Improving input data representation can improve recognition performance without modifying the underlying machine learning model.
- Unsuccessful experiments provide useful information for further optimization.
- Real-world testing is essential for understanding practical model performance.

### Evaluation Limitations

Each real-world evaluation contained only 20 handwritten samples.

Differences in handwriting between test runs may influence the observed accuracy. A larger fixed test dataset should be used for a more controlled comparison of preprocessing configurations.

### Conclusion

The final optimized preprocessing configuration achieved the highest observed real-world accuracy of 85%, representing an improvement of 15 percentage points over the initial configuration.

This experiment demonstrates the importance of iterative testing, error analysis and data-centric optimization in machine learning application development.

---

## 📷 21. Project Visualizations and Application Demo

### Week 1 Visualizations

- Sample handwritten digit images.
- KNN accuracy comparison.
- Actual versus predicted digit classifications.

### Week 2 Visualizations

- Four-model cross-validation comparison.
- Confusion matrix.
- Misclassification analysis.
- Misclassified handwritten digit gallery.
- MNIST sample images.
- MNIST prediction gallery.

### Week 3 Visualizations

- Original versus preprocessed handwritten images.
- Gradio drawing interface.
- Image upload interface.
- Top-3 prediction results.
- Real-world accuracy evaluation.
- Preprocessing accuracy comparison.

The application interface and prediction results demonstrate how the trained machine learning model can be integrated into an interactive system for practical handwritten digit recognition.

---

## 🚀 22. Installation and Setup

### Prerequisites

- Python
- Git
- Jupyter Notebook
- Required Python libraries
- Saved `digit_model.joblib` model

### Step 1: Clone the Repository

```bash
git clone https://github.com/Samarthpatil75/Week1-Handwritten-Digit-Classification.git
```

### Step 2: Navigate to the Project Directory

```bash
cd Week1-Handwritten-Digit-Classification
```

### Step 3: Create a Virtual Environment (Optional)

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
pip install -r requirements.txt
```

Alternatively, install the libraries manually:

```bash
pip install numpy pandas matplotlib scikit-learn joblib jupyter gradio pillow scipy
```

### Step 5: Run the Jupyter Notebooks

```bash
jupyter notebook
```

Open the required notebook and execute all cells.

An internet connection is required when downloading MNIST for the first time.

### Step 6: Launch the Gradio Application

Ensure that `digit_model.joblib` is available in the same directory as `app.py`.

```bash
python app.py
```

The application will start on a local server.

Open the URL displayed in the terminal, typically:

```text
http://127.0.0.1:7860
```

### Step 7: Use the Application

1. Open the Draw Digit or Upload Image tab.
2. Draw or upload a single handwritten digit.
3. Click the Submit button.
4. View the predicted digit and top-three probability scores.
5. Clear the input and repeat with another digit.

## 📦 23. Project Dependencies

The project uses the following Python libraries:

```text
numpy
pandas
matplotlib
scikit-learn
joblib
jupyter
gradio
pillow
scipy
```

Dependencies are managed through the `requirements.txt` file.

For reliable model loading, the installed Scikit-learn version should match the version used to train and serialize the original model.

SciPy is used for experimental advanced image alignment and may not be required by every preprocessing configuration.

## 📁 24. Project Structure

```text
Week1-Handwritten-Digit-Classification/
│
├── Week1_Handwritten_Digit_Classification.ipynb
├── Week2_Model_Comparison_MNIST.ipynb
├── Week3_Preprocessing_Test.ipynb
│
├── app.py
├── digit_model.joblib
├── requirements.txt
│
└── README.md
```

### File Description

| File | Description |
|---|---|
| Week 1 Notebook | Initial handwritten digit classification using KNN |
| Week 2 Notebook | Model comparison, cross-validation and MNIST classification |
| Week 3 Notebook | Image preprocessing and prediction testing |
| app.py | Main Gradio web application |
| digit_model.joblib | Serialized MNIST SVC model |
| requirements.txt | Required Python dependencies |
| README.md | Complete project documentation |

---

## 🎓 25. Learning Outcomes

Through this project, I gained practical experience in the following areas.

### Machine Learning

- Supervised machine learning algorithms.
- Classification model development.
- Hyperparameter comparison.
- Five-fold cross-validation.
- Feature scaling and Scikit-learn Pipelines.
- Preventing data leakage during preprocessing.
- Confusion matrix interpretation.
- Model error analysis.
- Model selection and evaluation.
- Model serialization and reusability.

### Image Processing

- Digital image representation.
- Grayscale image conversion.
- Image resizing and normalization.
- Background colour detection.
- Image inversion.
- Contrast enhancement.
- Bounding box detection.
- Image cropping and centering.
- Aspect ratio preservation.
- Experimental centre-of-mass alignment.

### Application Development

- Interactive web application development using Gradio.
- Machine learning model integration.
- Image upload and drawing interfaces.
- Prediction probability estimation.
- Input validation and exception handling.
- Dependency management.
- Local application execution.

### Experimental Analysis

- Real-world model performance evaluation.
- Preprocessing configuration comparison.
- Identifying unsuccessful optimization techniques.
- Iterative performance improvement.
- Understanding differences between benchmark and real-world data.
- Data-centric machine learning optimization.
- Measuring accuracy improvement and error reduction.

### Professional Development

- Version control using GitHub.
- Technical documentation.
- Machine learning project organization.
- Experimental result interpretation.
- Problem-solving and debugging.
- End-to-end machine learning application development.

## ⚠️ 26. Current Limitations

- The SVC model was trained using only 10,000 MNIST training images.
- The application is designed to recognize a single digit at a time.
- Unusual handwriting styles may reduce prediction accuracy.
- Complex backgrounds and poor lighting may affect uploaded image predictions.
- The final observed real-world accuracy is 85%, leaving opportunities for further improvement.
- Real-world evaluation was conducted using a limited sample of 20 handwritten digits per experiment.
- Differences between handwritten test samples may influence preprocessing comparisons.
- Prediction probabilities do not guarantee correct classifications.
- The application currently runs locally unless hosted on an external platform.

## 🔮 27. Future Improvements

- Hyperparameter optimization using GridSearchCV.
- Training on the complete MNIST training dataset.
- Data augmentation using rotations, translations and scaling.
- Implementing deep learning using Convolutional Neural Networks.
- Improving recognition of difficult handwritten digits.
- Evaluating the application on a larger real-world dataset.
- Creating a fixed benchmark dataset for preprocessing experiments.
- Improving image noise removal and preprocessing.
- Adding multiple-digit recognition.
- Adding prediction history and analytics.
- Deploying the application publicly using Hugging Face Spaces.
- Improving the web application interface and user experience.
- Supporting real-time handwritten digit predictions.
- Comparing traditional machine learning models with deep learning models.

## 📍 28. Internship Progress

| Week | Task | Status |
|---|---|---|
| Week 1 | Handwritten Digit Classification using KNN | Completed |
| Week 2 | Model Comparison and MNIST Classification | Completed |
| Week 3 | Gradio Web Application Development | Developed and Evaluated |
| Week 3 Stretch Goal | Image Preprocessing and Accuracy Optimization | Evaluated |

### Major Achievements

- Achieved 98.61% accuracy on the Scikit-learn Digits dataset.
- Achieved 96.35% accuracy on the MNIST dataset.
- Exceeded the MNIST accuracy requirement by 3.35 percentage points.
- Developed an interactive handwritten digit recognition application.
- Integrated a pretrained SVC model with Gradio.
- Improved observed real-world accuracy from 70% to 85%.
- Reduced observed real-world classification errors by 50%.
- Optimized image preprocessing without retraining the SVC model.
- Documented both successful and unsuccessful machine learning experiments.

## 🏁 29. Conclusion

This project successfully demonstrates the development of an end-to-end handwritten digit recognition system using machine learning and interactive web application technologies.

During Week 1, the project established the fundamentals of handwritten digit classification using K-Nearest Neighbours.

During Week 2, multiple classification algorithms were compared, and the Support Vector Classifier achieved the highest cross-validation accuracy of 98.61%.

The selected classifier achieved 98.61% accuracy on the Scikit-learn Digits dataset and 96.35% accuracy on the MNIST dataset, exceeding the internship's required performance target.

During Week 3, the trained MNIST model was integrated into an interactive Gradio web application supporting handwritten digit drawing, image uploading, prediction probabilities and error handling.

Initial real-world testing achieved 70% accuracy. The first advanced preprocessing experiment reduced accuracy to 45%, demonstrating that more complex preprocessing does not necessarily improve model performance.

Through further experimentation and preprocessing optimization, the final application achieved **85% real-world accuracy**, representing an observed improvement of 15 percentage points and a 50% reduction in classification errors.

The improvement was achieved without retraining the underlying SVC model, demonstrating the potential of data-centric machine learning and effective image preprocessing.

This project strengthened my practical understanding of the complete machine learning lifecycle, including data exploration, model training, model evaluation, image preprocessing, application development, experimental analysis and performance optimization.

---

## 👨‍💻 Author

**Samarth Patil**

Machine Learning Engineering Intern – SkillMe

Artificial Intelligence & Data Science Engineering Student

- GitHub: [@Samarthpatil75](https://github.com/Samarthpatil75)
- Repository: [Handwritten Digit Recognition](https://github.com/Samarthpatil75/Week1-Handwritten-Digit-Classification)

---

## ⭐ Support

If you found this project interesting or helpful, consider giving the repository a star.

**Learning by Building | Machine Learning | Artificial Intelligence | Data Science**
