QUIZZES = {
    "Python for ML": [
        {"q": "Which library is mainly used for numerical arrays in Python?", "options": ["Pandas", "NumPy", "Streamlit", "Flask"], "answer": "NumPy", "why": "NumPy provides efficient multidimensional arrays and numerical operations."},
        {"q": "Which Pandas structure represents tabular data?", "options": ["DataFrame", "Tensor", "Graph", "Tuple"], "answer": "DataFrame", "why": "A DataFrame stores data in labelled rows and columns."},
        {"q": "Which library is commonly used to build ML models?", "options": ["Scikit-learn", "Turtle", "Pygame", "Requests"], "answer": "Scikit-learn", "why": "Scikit-learn provides tools for preprocessing, training and evaluating models."},
        {"q": "What does a Python function help you do?", "options": ["Repeat reusable logic", "Only draw charts", "Create a database automatically", "Replace all variables"], "answer": "Repeat reusable logic", "why": "Functions package reusable instructions under a name."}
    ],
    "Data Preparation": [
        {"q": "What is a common way to handle missing numerical values?", "options": ["Delete every column", "Impute with a statistic", "Convert all values to text", "Duplicate the row"], "answer": "Impute with a statistic", "why": "A missing numerical value may be filled using a mean or median, depending on the data."},
        {"q": "What is a Pandas DataFrame?", "options": ["A 2D labelled data structure", "A machine-learning algorithm", "A chart type", "A Python loop"], "answer": "A 2D labelled data structure", "why": "A DataFrame is a two-dimensional structure with labelled axes."},
        {"q": "Why scale numerical features?", "options": ["To make features comparable in scale", "To add missing labels", "To remove the target", "To guarantee 100% accuracy"], "answer": "To make features comparable in scale", "why": "Scaling can help algorithms that are sensitive to feature magnitudes."},
        {"q": "What is data leakage?", "options": ["Using information unavailable at prediction time", "Saving a CSV file", "Plotting a histogram", "Removing duplicates"], "answer": "Using information unavailable at prediction time", "why": "Data leakage gives a model information it would not legitimately have when making predictions."}
    ],
    "Supervised Learning": [
        {"q": "What does labelled training data contain?", "options": ["Only images", "Inputs and known target values", "Only missing values", "No examples"], "answer": "Inputs and known target values", "why": "Supervised models learn from examples paired with known answers."},
        {"q": "Which task predicts a continuous numerical value?", "options": ["Clustering", "Regression", "Classification", "Association"], "answer": "Regression", "why": "Regression predicts numerical quantities such as price or temperature."},
        {"q": "Which task predicts categories?", "options": ["Classification", "Regression", "Scaling", "Imputation"], "answer": "Classification", "why": "Classification assigns examples to predefined categories."},
        {"q": "Which is an example of a classification task?", "options": ["Predicting house price", "Predicting tomorrow's temperature", "Classifying an email as spam or not spam", "Predicting a person's height"], "answer": "Classifying an email as spam or not spam", "why": "Spam detection predicts one of two categories."}
    ],
    "Unsupervised Learning": [
        {"q": "Does unsupervised learning require labelled target values?", "options": ["Always", "No", "Only for regression", "Only for classification"], "answer": "No", "why": "Unsupervised methods search for structure without labelled target values."},
        {"q": "What is the main purpose of clustering?", "options": ["Group similar data points", "Predict a continuous target", "Sort Python files", "Increase the number of labels"], "answer": "Group similar data points", "why": "Clustering groups observations based on similarity."},
        {"q": "What must be selected for basic K-Means?", "options": ["Number of clusters", "Number of CSV files", "Font size", "Browser type"], "answer": "Number of clusters", "why": "K-Means requires the number of clusters, commonly written as k."},
        {"q": "Which is an unsupervised algorithm?", "options": ["K-Means", "Linear Regression", "Logistic Regression", "Decision Tree Classifier"], "answer": "K-Means", "why": "K-Means is a clustering algorithm."}
    ],
    "Model Evaluation": [
        {"q": "Why keep a test dataset?", "options": ["To estimate performance on unseen data", "To train the model twice", "To make the dataset larger", "To remove all features"], "answer": "To estimate performance on unseen data", "why": "The test set provides an evaluation on examples not used for fitting."},
        {"q": "What does accuracy measure in classification?", "options": ["Fraction of predictions that are correct", "Training time only", "Number of features", "Number of clusters"], "answer": "Fraction of predictions that are correct", "why": "Accuracy is correct predictions divided by total predictions."},
        {"q": "What is overfitting?", "options": ["Model learns training data too specifically", "Model has no input", "Dataset has no rows", "All predictions are missing"], "answer": "Model learns training data too specifically", "why": "An overfit model may perform well on training data but poorly on unseen data."},
        {"q": "Which metric combines precision and recall?", "options": ["F1-score", "Mean", "Variance", "R-squared only"], "answer": "F1-score", "why": "F1-score is the harmonic mean of precision and recall."}
    ]
}
