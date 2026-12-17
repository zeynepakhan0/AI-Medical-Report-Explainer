
import sqlite3
import hashlib
import secrets
import hmac
import time
from pathlib import Path
from datetime import datetime, timezone

import streamlit as st


DB_PATH = Path(__file__).resolve().parent / "users.db"

ITERATIONS = 600_000
MAX_ATTEMPTS = 5
LOCK_SECONDS = 15 * 60


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def create_database():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS users (
                username TEXT PRIMARY KEY,
                salt TEXT NOT NULL,
                password_hash TEXT NOT NULL,
                email TEXT DEFAULT '',
                email_verified INTEGER DEFAULT 1,
                failed_attempts INTEGER DEFAULT 0,
                locked_until REAL DEFAULT NULL
            )
        """)

        columns = {
            row[1] for row in conn.execute(
                "PRAGMA table_info(users)"
            )
        }

        if "failed_attempts" not in columns:
            conn.execute(
                "ALTER TABLE users ADD COLUMN failed_attempts INTEGER DEFAULT 0"
            )

        if "locked_until" not in columns:
            conn.execute(
                "ALTER TABLE users ADD COLUMN locked_until REAL DEFAULT NULL"
            )

        if "email" not in columns:
            conn.execute(
                "ALTER TABLE users ADD COLUMN email TEXT DEFAULT ''"
            )

        if "email_verified" not in columns:
            conn.execute(
                "ALTER TABLE users ADD COLUMN email_verified INTEGER DEFAULT 1"
            )

        conn.execute("""
            CREATE TABLE IF NOT EXISTS saved_reports (
                report_id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL,
                report_title TEXT NOT NULL,
                original_report TEXT NOT NULL,
                analysis_result TEXT NOT NULL,
                created_at TEXT NOT NULL,
                FOREIGN KEY (username)
                    REFERENCES users(username)
                    ON DELETE CASCADE
            )
        """)


def hash_password(password, salt):
    return hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        bytes.fromhex(salt),
        ITERATIONS
    ).hex()


def create_user(username, password):
    salt = secrets.token_hex(16)
    password_hash = hash_password(password, salt)

    try:
        with get_connection() as conn:
            conn.execute("""
                INSERT INTO users (
                    username,
                    salt,
                    password_hash,
                    email,
                    email_verified,
                    failed_attempts,
                    locked_until
                )
                VALUES (?, ?, ?, '', 1, 0, NULL)
            """, (username, salt, password_hash))

        return True, "Account created successfully."

    except sqlite3.IntegrityError:
        return False, "This username is already registered."


def check_login(username, password):
    with get_connection() as conn:
        user = conn.execute("""
            SELECT salt, password_hash, failed_attempts, locked_until
            FROM users
            WHERE username = ?
        """, (username,)).fetchone()

        if user is None:
            return False, "Invalid username or password."

        salt, saved_hash, attempts, locked_until = user
        now = time.time()

        if locked_until and now < locked_until:
            remaining = int(locked_until - now)
            minutes = max(1, (remaining + 59) // 60)

            return False, (
                f"Too many failed attempts. Try again in {minutes} minute(s)."
            )

        entered_hash = hash_password(password, salt)

        if hmac.compare_digest(entered_hash, saved_hash):
            conn.execute("""
                UPDATE users
                SET failed_attempts = 0, locked_until = NULL
                WHERE username = ?
            """, (username,))

            return True, "Login successful."

        attempts += 1

        if attempts >= MAX_ATTEMPTS:
            conn.execute("""
                UPDATE users
                SET failed_attempts = 0, locked_until = ?
                WHERE username = ?
            """, (now + LOCK_SECONDS, username))

            return False, (
                "Too many failed attempts. Please try again in 15 minutes."
            )

        conn.execute("""
            UPDATE users
            SET failed_attempts = ?
            WHERE username = ?
        """, (attempts, username))

        return False, (
            f"Incorrect password. Remaining attempts: "
            f"{MAX_ATTEMPTS - attempts}."
        )


# -----------------------------------------
# SAVED REPORT FUNCTIONS
# -----------------------------------------

def save_report(username, report_title, original_report, analysis_result):
    created_at = datetime.now(timezone.utc).isoformat()

    try:
        with get_connection() as conn:
            conn.execute("""
                INSERT INTO saved_reports (
                    username,
                    report_title,
                    original_report,
                    analysis_result,
                    created_at
                )
                VALUES (?, ?, ?, ?, ?)
            """, (
                username,
                report_title,
                original_report,
                analysis_result,
                created_at
            ))

        return True, "Report saved successfully."

    except sqlite3.Error:
        return False, "The report could not be saved."


def get_saved_reports(username):
    with get_connection() as conn:
        return conn.execute("""
            SELECT report_id, report_title, created_at
            FROM saved_reports
            WHERE username = ?
            ORDER BY report_id DESC
        """, (username,)).fetchall()


def get_saved_report(username, report_id):
    with get_connection() as conn:
        return conn.execute("""
            SELECT report_id, report_title, original_report,
                   analysis_result, created_at
            FROM saved_reports
            WHERE username = ? AND report_id = ?
        """, (username, report_id)).fetchone()


def delete_saved_report(username, report_id):
    with get_connection() as conn:
        cursor = conn.execute("""
            DELETE FROM saved_reports
            WHERE username = ? AND report_id = ?
        """, (username, report_id))

        return cursor.rowcount > 0


# -----------------------------------------
# LOGIN AND SIGN-UP INTERFACE
# -----------------------------------------

def require_login():
    create_database()

    if st.session_state.get("logged_in", False):
        st.sidebar.success(
            f"Logged in as: {st.session_state.get('username', '')}"
        )

        if st.sidebar.button("Log Out"):
            st.session_state["logged_in"] = False
            st.session_state["username"] = ""
            st.rerun()

        return True

    st.title("AI Medical Report Explainer")
    st.subheader("Welcome")

    login_tab, signup_tab = st.tabs(["Log In", "Sign Up"])

    with login_tab:
        with st.form("login_form"):
            username = st.text_input("Username")
            password = st.text_input("Password", type="password")
            submitted = st.form_submit_button("Log In")

            if submitted:
                clean_username = username.strip()

                success, message = check_login(
                    clean_username,
                    password
                )

                if success:
                    st.session_state["logged_in"] = True
                    st.session_state["username"] = clean_username
                    st.rerun()
                else:
                    st.error(message)

    with signup_tab:
        with st.form("signup_form"):
            new_username = st.text_input("Choose a username")
            new_password = st.text_input(
                "Create a password",
                type="password"
            )
            confirm_password = st.text_input(
                "Confirm password",
                type="password"
            )

            submitted = st.form_submit_button("Create Account")

            if submitted:
                clean_username = new_username.strip()

                if not clean_username or not new_password:
                    st.error("Username and password are required.")

                elif len(new_password) < 8:
                    st.error(
                        "Password must contain at least 8 characters."
                    )

                elif new_password != confirm_password:
                    st.error("Passwords do not match.")

                else:
                    success, message = create_user(
                        clean_username,
                        new_password
                    )

                    if success:
                        st.success(
                            message + " You can now log in."
                        )
                    else:
                        st.error(message)

    return False
