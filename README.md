# 🔢 Handwritten Digit Classification using Machine Learning

## 📌 1. Project Overview

This project focuses on building a **Handwritten Digit Classification System** using Machine Learning.

The objective is to train a machine learning model that can recognize handwritten digits (0–9) from image pixel data.

The project uses the built-in Digits dataset provided by Scikit-learn and implements the **K-Nearest Neighbours (KNN)** classification algorithm.

This project was completed as part of **Week 1 of my Machine Learning Engineering Internship at SkillMe**.

## 🎯 2. Project Objectives

- Understand how digital images are represented using pixel values.
- Load and explore a handwritten digit dataset.
- Understand features (X) and labels (y).
- Perform training and testing data separation.
- Implement a K-Nearest Neighbours classifier.
- Evaluate model performance using accuracy.
- Compare different K values.
- Visualize actual and predicted classifications.

## 🛠️ 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| NumPy | Numerical operations |
| Pandas | Data manipulation |
| Matplotlib | Data visualization |
| Scikit-learn | Machine Learning |
| Jupyter Notebook | Development environment |

## 📊 4. Dataset Information

**Dataset:** Scikit-learn Digits Dataset

The dataset contains handwritten digit images representing numbers from 0 to 9.

| Attribute | Details |
|---|---|
| Total Images | 1797 |
| Image Dimensions | 8 × 8 pixels |
| Features per Image | 64 |
| Classes | 10 (0–9) |
| Data Type | Numerical pixel values |

Each image is represented as a grid of 8 rows and 8 columns. These 64 pixel values are used as input features for the machine learning model.

## ⚙️ 5. Project Workflow

The project follows these machine learning steps:

1. Import required Python libraries.
2. Load the handwritten digits dataset.
3. Explore dataset dimensions and labels.
4. Visualize the first 10 handwritten images.
5. Separate features (X) and labels (y).
6. Split the dataset into training and testing sets.
7. Train the KNN classification model.
8. Evaluate the model using test accuracy.
9. Compare different K values.
10. Visualize actual vs predicted results.

## 🧠 6. Machine Learning Algorithm

### K-Nearest Neighbours (KNN)

KNN is a supervised machine learning algorithm used for classification.

It predicts the class of a new data point by identifying its nearest neighbours in the training dataset and selecting the majority class.

### K Values Tested

The following neighbour values were evaluated:

- K = 1
- K = 3
- K = 5
- K = 9

The best-performing K value was selected based on test accuracy.

## 📈 7. Model Evaluation

The dataset was divided into training and testing subsets.

| Dataset | Percentage |
|---|---:|
| Training Data | 80% |
| Testing Data | 20% |

**Random State:** 42

### KNN Accuracy Comparison

| K Value | Test Accuracy |
|---|---|
| 1 | 97.77% |
| 3 | 98.33% |
| 5 | 98.61% |
| 9 | 98.05% |

**Best K Value:** 5

**Best Test Accuracy:** 98.61%

## 📉 8. Visualizations

The project includes the following visualizations:

- First 10 handwritten digit images.
- Accuracy comparison chart for different K values.
- Actual vs predicted digit classification results.

These visualizations help understand the dataset and evaluate the model's performance.

## 🚀 9. How to Run the Project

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
pip install numpy pandas matplotlib scikit-learn jupyter
```

### Step 4: Start Jupyter Notebook

```bash
jupyter notebook
```

### Step 5: Open the notebook

Open `Week1_Handwritten_Digit_Classification.ipynb` and run all cells.

## 📁 10. Project Structure

```text
Week1-Handwritten-Digit-Classification/
│
├── Week1_Handwritten_Digit_Classification.ipynb
│
└── README.md
```

## 🎓 11. Learning Outcomes

Through this project, I gained practical experience in:

- Understanding image data and pixel representation.
- Working with NumPy arrays and Pandas DataFrames.
- Exploring datasets using Matplotlib.
- Understanding supervised machine learning.
- Training and evaluating classification models.
- Comparing model performance using different hyperparameters.
- Working with Jupyter Notebook and GitHub.

## 🏁 12. Conclusion

Successfully implemented a handwritten digit classification system using the K-Nearest Neighbours algorithm and Scikit-learn.

Experimented with different K values to identify the best-performing model configuration and evaluated its performance on unseen testing data.

This project provided practical exposure to the fundamental machine learning workflow, including data loading, exploration, training, testing, evaluation and visualization.

## 👨‍💻 Author

**Samarth Patil**

Machine Learning Engineering Intern – SkillMe

- GitHub: [@Samarthpatil75](https://github.com/Samarthpatil75)
- Project Repository: [Handwritten Digit Classification](https://github.com/Samarthpatil75/Week1-Handwritten-Digit-Classification)

---

⭐ If you found this project interesting, consider giving the repository a star!

#SkillMe #MachineLearning #Python #DataScience #ArtificialIntelligence
