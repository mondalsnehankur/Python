# Learning material used by the Learn ML page.
MODULES = [
    {
        "id": "python_ml",
        "title": "Python for Machine Learning",
        "level": "Beginner",
        "lessons": [
            ("python_intro", "Python basics", "Python is widely used in ML because it has readable syntax and a large ecosystem. Review variables, data types, conditions, loops and functions."),
            ("python_libraries", "Important libraries", "NumPy supports numerical arrays, Pandas handles tabular data, Matplotlib and Plotly create charts, and Scikit-learn provides machine-learning tools.")
        ]
    },
    {
        "id": "data",
        "title": "NumPy, Pandas and Data Preparation",
        "level": "Beginner",
        "lessons": [
            ("numpy_arrays", "NumPy arrays", "NumPy arrays store numerical data efficiently and support vectorized calculations such as mean, standard deviation and matrix operations."),
            ("pandas_data", "Working with data", "Pandas DataFrames represent rows and columns. Common operations include reading CSV files, inspecting data, filtering rows and selecting columns."),
            ("preprocessing", "Data preprocessing", "Preprocessing includes handling missing values, removing duplicates, encoding categories and scaling numerical features. Fit transformations on training data to avoid data leakage.")
        ]
    },
    {
        "id": "supervised",
        "title": "Supervised Learning",
        "level": "Intermediate",
        "lessons": [
            ("supervised_intro", "What is supervised learning?", "Supervised learning trains a model using labelled examples. Each training example contains input features and a known target."),
            ("regression", "Regression", "Regression predicts a continuous value, such as a house price or temperature. Linear regression models a relationship between input features and a numerical target."),
            ("classification", "Classification", "Classification predicts a category, such as spam or not spam. Logistic regression, decision trees and support vector machines are common classifiers.")
        ]
    },
    {
        "id": "unsupervised",
        "title": "Unsupervised Learning",
        "level": "Intermediate",
        "lessons": [
            ("unsupervised_intro", "What is unsupervised learning?", "Unsupervised learning finds patterns in data without labelled target values."),
            ("clustering", "Clustering and K-Means", "Clustering groups similar data points. K-Means assigns points to a chosen number of clusters by iteratively updating cluster centres.")
        ]
    },
    {
        "id": "evaluation",
        "title": "Model Evaluation",
        "level": "Intermediate",
        "lessons": [
            ("train_test", "Training and testing", "A dataset is commonly divided into training and test sets. The model learns from training data and is evaluated on unseen test data."),
            ("metrics", "Evaluation metrics", "Accuracy measures the fraction of correct classifications. Precision, recall and F1-score provide additional insight, especially when classes are imbalanced.")
        ]
    }
]

def all_lessons():
    return [
        {"id": lesson_id, "title": title, "module": module["title"]}
        for module in MODULES
        for lesson_id, title, _ in module["lessons"]
    ]
