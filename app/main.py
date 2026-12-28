import os
from contextlib import closing
from functools import wraps

from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    session,
    jsonify
)

from werkzeug.security import check_password_hash

from app.database import get_db, init_db


app = Flask(__name__)

app.config.update(
    SECRET_KEY=os.environ["SECRET_KEY"],
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE="Lax",
    SESSION_COOKIE_SECURE=False
)

init_db()


def login_required(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        if "user_id" not in session:
            if request.path.startswith("/api/"):
                return jsonify({
                    "error": "Authentication required"
                }), 401

            return redirect(url_for("login"))

        return function(*args, **kwargs)

    return wrapper


@app.route("/")
def index():
    if "user_id" in session:
        return redirect(url_for("dashboard"))

    return redirect(url_for("login"))


@app.route("/login", methods=["GET", "POST"])
def login():
    error = None

    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")

        with closing(get_db()) as conn:
            user = conn.execute(
                """
                SELECT * FROM users
                WHERE username = ?
                """,
                (username,)
            ).fetchone()

        if user and check_password_hash(
            user["password_hash"], password
        ):
            session.clear()

            session["user_id"] = user["id"]
            session["username"] = user["username"]
            session["role"] = user["role"]

            return redirect(url_for("dashboard"))

        error = "Invalid username or password."

    return render_template(
        "login.html",
        error=error
    )


@app.route("/logout", methods=["POST"])
@login_required
def logout():
    session.clear()
    return redirect(url_for("login"))


@app.route("/dashboard")
@login_required
def dashboard():

    with closing(get_db()) as conn:

        if session["role"] in ("admin", "officer"):
            borrowers = conn.execute("""
                SELECT
                    b.id,
                    b.full_name,
                    b.identity_reference,
                    l.amount,
                    l.outstanding_balance,
                    l.status
                FROM borrowers b
                JOIN loans l
                    ON b.id = l.borrower_id
                ORDER BY b.id
            """).fetchall()

        else:
            borrowers = conn.execute("""
                SELECT
                    b.id,
                    b.full_name,
                    b.identity_reference,
                    l.amount,
                    l.outstanding_balance,
                    l.status
                FROM borrowers b
                JOIN loans l
                    ON b.id = l.borrower_id
                WHERE b.user_id = ?
            """, (session["user_id"],)).fetchall()

    return render_template(
        "dashboard.html",
        borrowers=borrowers,
        username=session["username"],
        role=session["role"]
    )


@app.route("/api/health")
def health():
    return jsonify({
        "status": "ok",
        "environment": "local staging",
        "sample_data": True
    })


@app.route("/api/borrowers")
@login_required
def api_borrowers():

    with closing(get_db()) as conn:

        if session["role"] in ("admin", "officer"):
            rows = conn.execute("""
                SELECT
                    id,
                    full_name,
                    identity_reference,
                    email,
                    is_sample
                FROM borrowers
                ORDER BY id
            """).fetchall()

        else:
            rows = conn.execute("""
                SELECT
                    id,
                    full_name,
                    identity_reference,
                    email,
                    is_sample
                FROM borrowers
                WHERE user_id = ?
            """, (session["user_id"],)).fetchall()

    return jsonify([dict(row) for row in rows])


@app.route("/api/borrowers/<int:borrower_id>")
@login_required
def api_borrower_detail(borrower_id):

    with closing(get_db()) as conn:

        if session["role"] in ("admin", "officer"):
            row = conn.execute("""
                SELECT * FROM borrowers
                WHERE id = ?
            """, (borrower_id,)).fetchone()

        else:
            row = conn.execute("""
                SELECT * FROM borrowers
                WHERE id = ? AND user_id = ?
            """, (
                borrower_id,
                session["user_id"]
            )).fetchone()

    if row is None:
        return jsonify({
            "error": "Borrower not found"
        }), 404

    return jsonify(dict(row))


@app.route("/api/loans")
@login_required
def api_loans():

    with closing(get_db()) as conn:

        if session["role"] in ("admin", "officer"):
            rows = conn.execute("""
                SELECT * FROM loans
                ORDER BY id
            """).fetchall()

        else:
            rows = conn.execute("""
                SELECT l.*
                FROM loans l
                JOIN borrowers b
                    ON l.borrower_id = b.id
                WHERE b.user_id = ?
            """, (session["user_id"],)).fetchall()

    return jsonify([dict(row) for row in rows])


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=8080,
        debug=False
    )
