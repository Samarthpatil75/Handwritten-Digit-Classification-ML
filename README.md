# 🔢 Handwritten Digit Classification using Machine Learning

## 📌 1. Project Overview

This project focuses on developing a Handwritten Digit Classification System using Machine Learning to recognize handwritten digits from 0 to 9.

The project was developed as part of my **Machine Learning Engineering Internship at SkillMe**.

During Week 1, the project focused on understanding image data and implementing the K-Nearest Neighbours classification algorithm.

During Week 2, the project was extended to compare multiple classification algorithms, perform cross-validation, analyze misclassifications, evaluate feature scaling and train a model on the larger MNIST dataset.

The final Support Vector Classifier achieved **98.61% accuracy on the Scikit-learn Digits dataset and 96.35% accuracy on the MNIST dataset**.

## 🎯 2. Project Objectives

- Understand digital image representation using pixel values.
- Explore and visualize handwritten digit datasets.
- Implement supervised machine learning classification algorithms.
- Compare different K values in KNN.
- Perform fair model comparison using 5-fold cross-validation.
- Analyze the impact of feature scaling.
- Evaluate classification performance using a confusion matrix.
- Identify and analyze misclassified digits.
- Train a classification model on the MNIST dataset.
- Save and reload trained models using Joblib.

## 🛠️ 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| NumPy | Numerical operations |
| Pandas | Data manipulation and analysis |
| Matplotlib | Data visualization |
| Scikit-learn | Machine learning and evaluation |
| Joblib | Model serialization |
| Jupyter Notebook | Development environment |
| GitHub | Version control and project hosting |

## 📊 4. Dataset Information

Two handwritten digit datasets were used during this project.

| Attribute | Scikit-learn Digits | MNIST |
|---|---:|---:|
| Total Images | 1,797 | 70,000 |
| Image Dimensions | 8 × 8 | 28 × 28 |
| Features per Image | 64 | 784 |
| Number of Classes | 10 | 10 |
| Original Pixel Range | 0–16 | 0–255 |
| Target Classes | 0–9 | 0–9 |

The Scikit-learn Digits dataset was used for initial model development and comparison, while MNIST was used to evaluate classification performance on higher-resolution images.

---

## 📅 5. Week 1 – Handwritten Digit Classification using KNN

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

## 📅 6. Week 2 – Model Comparison and MNIST Classification

Week 2 focused on improving the model evaluation process and extending the project to the MNIST dataset.

### Machine Learning Algorithms

Four classification algorithms were implemented and compared:

**Logistic Regression**

A classification algorithm that estimates class probabilities and learns decision boundaries between different classes.

**K-Nearest Neighbours**

A distance-based algorithm that classifies observations using their nearest neighbours.

**Support Vector Classifier (SVC)**

A classification algorithm that identifies optimal decision boundaries. The RBF kernel allows it to capture nonlinear relationships in image data.

**Random Forest**

An ensemble learning algorithm that combines multiple decision trees to improve classification performance.

## 📈 7. Five-Fold Cross-Validation Results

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

## ⚖️ 8. Feature Scaling Analysis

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

## 📉 9. Final Model Evaluation

The selected SVC model was trained on the complete training dataset and evaluated on the test dataset.

| Evaluation Metric | Result |
|---|---:|
| Final Model | SVC |
| Digits Test Accuracy | **98.61%** |
| StandardScaler Applied | No |
| Test Samples | 360 |
| Most Common Misclassification | Actual 5 → Predicted 6 |

### Confusion Matrix Analysis

A confusion matrix was generated to identify correct and incorrect classifications across all ten digit classes.

The most common misclassification identified was the handwritten digit **5 being incorrectly predicted as 6**.

### Misclassification Analysis

Similar curved strokes and variations in handwriting may make certain representations of digits 5 and 6 difficult to distinguish.

The low resolution of the original 8 × 8 images may also contribute to the loss of distinguishing visual features.

## 🧠 10. MNIST Classification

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

## 💾 11. Model Saving and Reusability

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

To make predictions on a new 28 × 28 grayscale image represented as a NumPy array:

```python
image = image.reshape(1, 784).astype("float32") / 255.0

prediction = model.predict(image)

print("Predicted Digit:", prediction[0])
```

The input image should have the same pixel representation and normalization as the training dataset.

Prediction probabilities can also be obtained using:

```python
probabilities = model.predict_proba(image)

print("Confidence:", probabilities.max() * 100)
```

This saved model can be reused in future application development and deployment.

## 📊 12. Project Visualizations

The project includes the following visualizations:

- Sample handwritten digit images.
- KNN accuracy comparison.
- Actual versus predicted digit classifications.
- Four-model cross-validation comparison.
- Confusion matrix.
- Misclassified handwritten digit gallery.
- MNIST sample images.
- MNIST prediction gallery.

These visualizations help explain model performance and identify classification errors.

## 🚀 13. How to Run the Project

### Step 1: Clone the repository

```bash
git clone https://github.com/Samarthpatil75/Week1-Handwritten-Digit-Classification.git
```

### Step 2: Navigate to the project directory

```bash
cd Week1-Handwritten-Digit-Classification
```

### Step 3: Install required libraries

```bash
pip install numpy pandas matplotlib scikit-learn joblib jupyter
```

### Step 4: Launch Jupyter Notebook

```bash
jupyter notebook
```

### Step 5: Open and run the notebooks

Open the Week 1 or Week 2 notebook and execute all cells.

An internet connection is required when downloading MNIST for the first time.

## 📁 14. Project Structure

```text
Week1-Handwritten-Digit-Classification/
│
├── Week1_Handwritten_Digit_Classification.ipynb
├── Week2_Model_Comparison_MNIST.ipynb
├── digit_model.joblib
└── README.md
```

## 🎓 15. Learning Outcomes

Through this project, I gained practical experience in:

- Image preprocessing and normalization.
- Supervised machine learning algorithms.
- Fair model comparison using cross-validation.
- Feature scaling and Scikit-learn Pipelines.
- Preventing data leakage during preprocessing.
- Confusion matrix interpretation.
- Model error analysis.
- Working with larger image datasets.
- Model serialization and reusability.
- Machine learning project documentation.
- Version control using GitHub.

## 🔮 16. Future Improvements

- Hyperparameter optimization using GridSearchCV.
- Training on the complete MNIST training dataset.
- Implementing deep learning using Convolutional Neural Networks.
- Developing an interactive handwritten digit recognition application.
- Deploying the trained model as a web application.
- Supporting real-time handwritten digit predictions.

## 🏁 17. Conclusion

This project successfully demonstrates the development of a handwritten digit classification system using traditional machine learning algorithms.

The Support Vector Classifier achieved the highest cross-validation accuracy of 98.61% among the four evaluated models.

The final classifier achieved 98.61% test accuracy on the Scikit-learn Digits dataset and 96.35% test accuracy on the MNIST dataset, exceeding the internship's required performance target.

This project strengthened my understanding of machine learning evaluation, feature preprocessing, model selection, error analysis and model reusability.

## 👨‍💻 Author

**Samarth Patil**

Machine Learning Engineering Intern – SkillMe

Artificial Intelligence & Data Science Engineering Student

- GitHub: [@Samarthpatil75](https://github.com/Samarthpatil75)
- Repository: [Handwritten Digit Classification](https://github.com/Samarthpatil75/Week1-Handwritten-Digit-Classification)

---

⭐ If you found this project interesting, consider giving the repository a star!
