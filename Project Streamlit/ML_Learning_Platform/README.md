# ML Learning Hub

A Streamlit application for learning machine learning, attempting quizzes, experimenting with algorithms and tracking progress.

## Features
- Learning modules with lesson completion tracking
- Topic-wise MCQ quizzes with instant marking and explanations
- Dashboard with progress and study activity
- Analytics for quiz scores and study time
- Interactive Linear Regression, Classification and K-Means playground
- SQLite database to preserve progress between sessions

## Requirements
Python 3.10 or newer is recommended.

## Setup

Open a terminal in this project folder and run:

```bash
python -m venv .venv
```

Activate the environment on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

Install the packages:

```bash
python -m pip install -r requirements.txt
```

Run the application:

```bash
python -m streamlit run main.py
```

The application opens in your browser. The database file `ml_learning.db` is created automatically when the app starts.

## Project structure

```text
ML_Learning_Platform/
│
├── main.py
├── dashboard.py
├── learning.py
├── quizzes.py
├── quiz_data.py
├── analytics.py
├── playground.py
├── content.py
├── database.py
├── requirements.txt
└── README.md
```

## Notes
- Progress and quiz attempts are stored locally in `ml_learning.db`.
- To reset all saved progress, close the app and delete `ml_learning.db`. It will be recreated the next time the app runs.
- This is a local learning project. It does not include user accounts or cloud synchronization.
