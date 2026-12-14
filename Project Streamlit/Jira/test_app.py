"""Unit tests for the database and login functions.  Run: python -m unittest -v"""
import os
import sqlite3
import tempfile
import unittest

import app


class TrackerTests(unittest.TestCase):
    def setUp(self):
        # Each test gets its own empty database, so tracker.db is never touched.
        self.folder = tempfile.TemporaryDirectory()
        self.original = app.DB_FILE
        app.DB_FILE = os.path.join(self.folder.name, "test.db")
        app.init_db()

    def tearDown(self):
        app.DB_FILE = self.original
        self.folder.cleanup()

    def add_ticket(self, project_id=1):
        app.run_query(
            """INSERT INTO tickets (project_id, title, type, priority, status,
               assignee, created, deadline) VALUES (?,?,?,?,?,?,?,?)""",
            (project_id, "Login fails", "Bug", "High", "Open", "", "2026-01-01", "2026-01-08"))

    def test_create_and_read_ticket(self):
        app.run_query("INSERT INTO projects (name) VALUES (?)", ("Demo",))
        self.add_ticket()
        df = app.get_tickets()
        self.assertEqual(df["project"].tolist(), ["Demo"])
        self.assertEqual(df["title"].tolist(), ["Login fails"])

    def test_ticket_needs_existing_project(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.add_ticket(project_id=99)

    def test_correct_and_wrong_password(self):
        self.assertIsNone(app.create_user("Asha", "password123", "admin"))
        self.assertEqual(app.check_login("asha", "password123"), "admin")
        self.assertIsNone(app.check_login("asha", "wrongpassword"))

    def test_short_password_rejected(self):
        self.assertIsNotNone(app.create_user("ravi", "short", "tester"))

    def test_duplicate_user_rejected(self):
        app.create_user("ravi", "password123", "tester")
        self.assertIsNotNone(app.create_user("RAVI", "password123", "tester"))


if __name__ == "__main__":
    unittest.main()
