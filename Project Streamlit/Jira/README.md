# Software Project and Bug Tracker

A small issue tracker built with Streamlit, SQLite, Pandas and Plotly.

## Features
- Projects and tickets (bug, task, feature) with priority, status, assignee and deadline
- Search, filter, update, delete and CSV export
- Dashboard: status, priority, workload, timeline and overdue tickets
- Login with admin, tester and developer roles; salted PBKDF2 password hashes

## Run locally
    pip install -r requirements.txt
    streamlit run app.py

On first launch, create the admin account.

## Test
    python -m unittest -v

## Deploy on Streamlit Community Cloud
1. Push `app.py`, `test_app.py`, `requirements.txt`, `README.md` and `.gitignore` to a GitHub repository.
2. Sign in at https://share.streamlit.io with GitHub.
3. Create an app, choose the repository and branch, and set the main file to `app.py`.
4. Deploy, then create the admin account immediately.

## Limitations
- The SQLite file on Community Cloud is not permanent: data and accounts can be lost on restart.
- Until an admin exists, any visitor can create it.
- No limit on repeated login attempts, and refreshing the page logs you out.
