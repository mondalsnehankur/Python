"""Software Project and Bug Tracker (Streamlit + SQLite + Plotly).

Install:  pip install streamlit pandas plotly
Run:      streamlit run app.py
"""
import hashlib
import hmac
import os
import sqlite3
from contextlib import closing
from datetime import date, timedelta

import pandas as pd
import plotly.express as px
import streamlit as st

DB_FILE = "tracker.db"
TYPES = ["Bug", "Task", "Feature"]
PRIORITIES = ["Low", "Medium", "High", "Critical"]
STATUSES = ["Open", "In Progress", "Testing", "Closed"]
ROLES = ["admin", "developer", "tester"]


# ---------------- Database layer ----------------
def run_query(sql, params=()):
    """Run a statement that changes data."""
    with closing(sqlite3.connect(DB_FILE)) as conn, conn:
        conn.execute("PRAGMA foreign_keys = ON")
        conn.execute(sql, params)


def read_df(sql, params=()):
    """Run a SELECT and return a DataFrame."""
    with closing(sqlite3.connect(DB_FILE)) as conn:
        return pd.read_sql_query(sql, conn, params=params)


def init_db():
    run_query("""CREATE TABLE IF NOT EXISTS projects (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL UNIQUE)""")
    run_query("""CREATE TABLE IF NOT EXISTS tickets (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        project_id INTEGER NOT NULL REFERENCES projects(id),
        title TEXT NOT NULL,
        type TEXT NOT NULL,
        priority TEXT NOT NULL,
        status TEXT NOT NULL,
        assignee TEXT,
        created TEXT NOT NULL,
        deadline TEXT NOT NULL)""")


    run_query("""CREATE TABLE IF NOT EXISTS users (
        username TEXT PRIMARY KEY,
        salt BLOB NOT NULL,
        password_hash BLOB NOT NULL,
        role TEXT NOT NULL)""")


# ---------------- Authentication ----------------
def hash_password(password, salt):
    return hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 200_000)


def create_user(username, password, role):
    """Return an error message, or None on success."""
    username = username.strip().lower()
    if not username or len(password) < 8:
        return "Enter a username and a password of at least 8 characters."
    salt = os.urandom(16)
    try:
        run_query("INSERT INTO users VALUES (?,?,?,?)",
                  (username, salt, hash_password(password, salt), role))
    except sqlite3.IntegrityError:
        return "That username already exists."
    return None


def check_login(username, password):
    """Return the user's role if the password is correct, else None."""
    with closing(sqlite3.connect(DB_FILE)) as conn:
        row = conn.execute(
            "SELECT salt, password_hash, role FROM users WHERE username=?",
            (username.strip().lower(),)).fetchone()
    if row and hmac.compare_digest(row[1], hash_password(password, row[0])):
        return row[2]
    return None


def login_page():
    first_run = read_df("SELECT username FROM users").empty
    st.header("Create the admin account" if first_run else "Log in")
    with st.form("login_form"):
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        submitted = st.form_submit_button("Create admin" if first_run else "Log in")
    if not submitted:
        return
    if first_run:
        error = create_user(username, password, "admin")
        if error:
            st.error(error)
            return
    role = check_login(username, password)
    if role:
        st.session_state.user = username.strip().lower()
        st.session_state.role = role
        st.rerun()
    st.error("Wrong username or password.")


def users_page():
    st.header("Users")
    with st.form("user_form", clear_on_submit=True):
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        role = st.selectbox("Role", ROLES, index=1)
        if st.form_submit_button("Add user"):
            error = create_user(username, password, role)
            if error:
                st.error(error)
            else:
                st.success("User added.")
    st.dataframe(read_df("SELECT username, role FROM users ORDER BY username"),
                 hide_index=True)


def get_tickets():
    return read_df("""SELECT t.id, p.name AS project, t.title, t.type, t.priority,
                             t.status, t.assignee, t.created, t.deadline
                      FROM tickets t JOIN projects p ON p.id = t.project_id
                      ORDER BY t.id DESC""")


# ---------------- Pages ----------------
def add_page():
    st.header("Add data")

    if st.session_state.role == "admin":
        with st.form("project_form", clear_on_submit=True):
            name = st.text_input("New project name")
            if st.form_submit_button("Add project"):
                if not name.strip():
                    st.error("Project name is required.")
                else:
                    try:
                        run_query("INSERT INTO projects (name) VALUES (?)", (name.strip(),))
                        st.success("Project added.")
                    except sqlite3.IntegrityError:
                        st.error("That project already exists.")

    projects = read_df("SELECT id, name FROM projects ORDER BY name")
    if projects.empty:
        st.info("An admin must add a project first.")
        return
    ids = dict(zip(projects["name"], projects["id"]))

    with st.form("ticket_form", clear_on_submit=True):
        st.subheader("New ticket")
        project = st.selectbox("Project", list(ids))
        title = st.text_input("Title")
        c1, c2, c3 = st.columns(3)
        kind = c1.selectbox("Type", TYPES)
        priority = c2.selectbox("Priority", PRIORITIES, index=1)
        status = c3.selectbox("Status", STATUSES)
        assignee = st.text_input("Assignee")
        deadline = st.date_input("Deadline", date.today() + timedelta(days=7))
        if st.form_submit_button("Create ticket"):
            if not title.strip():
                st.error("Title is required.")
            else:
                run_query(
                    """INSERT INTO tickets (project_id, title, type, priority, status,
                       assignee, created, deadline) VALUES (?,?,?,?,?,?,?,?)""",
                    (int(ids[project]), title.strip(), kind, priority, status,
                     assignee.strip(), date.today().isoformat(), deadline.isoformat()),
                )
                st.success("Ticket created.")


def manage_page():
    st.header("Tickets")
    df = get_tickets()
    if df.empty:
        st.info("No tickets yet.")
        return

    c1, c2, c3 = st.columns(3)
    f_project = c1.multiselect("Project", sorted(df["project"].unique()))
    f_status = c2.multiselect("Status", STATUSES)
    search = c3.text_input("Search title")

    view = df
    if f_project:
        view = view[view["project"].isin(f_project)]
    if f_status:
        view = view[view["status"].isin(f_status)]
    if search:
        view = view[view["title"].str.contains(search, case=False, regex=False)]

    st.dataframe(view, hide_index=True)
    st.download_button("Download CSV", view.to_csv(index=False), "tickets.csv", "text/csv")

    role = st.session_state.role
    st.subheader("Update ticket")
    labels = {int(r.id): f"#{r.id} {r.title}" for r in df.itertuples()}
    ticket_id = st.selectbox("Ticket", list(labels), format_func=labels.get)
    row = df[df["id"] == ticket_id].iloc[0]

    c1, c2, c3 = st.columns(3)
    status = c1.selectbox("New status", STATUSES,
                          index=STATUSES.index(row["status"]), key=f"s{ticket_id}")
    priority = c2.selectbox("New priority", PRIORITIES,
                            index=PRIORITIES.index(row["priority"]), key=f"p{ticket_id}",
                            disabled=role == "developer")
    assignee = c3.text_input("New assignee", row["assignee"] or "", key=f"a{ticket_id}",
                             disabled=role != "admin")

    if st.button("Save changes"):
        run_query("UPDATE tickets SET status=?, priority=?, assignee=? WHERE id=?",
                  (status, priority, assignee.strip(), ticket_id))
        st.rerun()

    if role != "admin":
        return
    confirm = st.checkbox("Confirm delete", key=f"d{ticket_id}")
    if st.button("Delete ticket", disabled=not confirm):
        run_query("DELETE FROM tickets WHERE id=?", (ticket_id,))
        st.rerun()


def dashboard_page():
    st.header("Dashboard")
    df = get_tickets()
    if df.empty:
        st.info("Add some tickets to see the charts.")
        return

    choice = st.selectbox("Project", ["All"] + sorted(df["project"].unique()))
    if choice != "All":
        df = df[df["project"] == choice]

    open_df = df[df["status"] != "Closed"]
    overdue = open_df[open_df["deadline"] < date.today().isoformat()]
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total", len(df))
    c2.metric("Not closed", len(open_df))
    c3.metric("Closed", len(df) - len(open_df))
    c4.metric("Overdue", len(overdue))

    left, right = st.columns(2)
    left.plotly_chart(px.pie(df, names="status", title="Tickets by status", hole=0.4))

    by_priority = (df["priority"].value_counts().reindex(PRIORITIES, fill_value=0)
                   .rename_axis("priority").reset_index(name="tickets"))
    right.plotly_chart(px.bar(by_priority, x="priority", y="tickets",
                              title="Tickets by priority"))

    workload = df.assign(assignee=df["assignee"].replace("", "Unassigned"))
    st.plotly_chart(px.histogram(workload, y="assignee", color="status",
                                 title="Team workload"))

    timeline = df.assign(start=pd.to_datetime(df["created"]),
                         end=pd.to_datetime(df["deadline"]) + pd.Timedelta(days=1),
                         label="#" + df["id"].astype(str) + " " + df["title"])
    timeline = timeline[timeline["end"] > timeline["start"]]
    if not timeline.empty:
        fig = px.timeline(timeline, x_start="start", x_end="end", y="label",
                          color="status", title="Timeline (created to deadline)")
        fig.update_yaxes(autorange="reversed", title=None)
        st.plotly_chart(fig)

    if not overdue.empty:
        st.subheader("Overdue tickets")
        st.dataframe(overdue, hide_index=True)


# ---------------- App entry ----------------
def main():
    st.set_page_config(page_title="Bug Tracker", layout="wide")
    init_db()
    st.title("Software Project and Bug Tracker")

    if "user" not in st.session_state:
        login_page()
        st.stop()

    st.sidebar.write(f"Signed in as **{st.session_state.user}** ({st.session_state.role})")

    PAGES = {"Dashboard": dashboard_page, "Tickets": manage_page}
    if st.session_state.role in ("admin", "tester"):
        PAGES["Add data"] = add_page
    if st.session_state.role == "admin":
        PAGES["Users"] = users_page
    choice = st.sidebar.radio("Menu", list(PAGES))

    if st.sidebar.button("Log out"):
        st.session_state.clear()
        st.rerun()

    PAGES[choice]()


if __name__ == "__main__":
    main()
