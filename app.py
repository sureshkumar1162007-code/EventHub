from flask import Flask, render_template, request, redirect, url_for, flash, session
import mysql.connector
from mysql.connector import Error
from functools import wraps
import os

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "change-this-secret-key")

DB_CONFIG = {
    "host": os.environ.get("DB_HOST", "localhost"),
    "port": int(os.environ.get("DB_PORT", 4000)),
    "user": os.environ.get("DB_USER", "root"),
    "password": os.environ.get("DB_PASSWORD", ""),
    "database": os.environ.get("DB_NAME", "eventhub"),
    "ssl_ca": os.path.join(app.root_path, "isrgrootx1.pem"),
    "ssl_verify_cert": True,
    "ssl_verify_identity": True
}


def get_db():
    return mysql.connector.connect(**DB_CONFIG)


def admin_required(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        if not session.get("admin"):
            flash("Please log in as admin first.", "error")
            return redirect(url_for("admin_login"))
        return fn(*args, **kwargs)
    return wrapper


@app.route("/")
def index():
    try:
        conn = get_db()
        cur = conn.cursor(dictionary=True)
        cur.execute("SELECT * FROM events ORDER BY event_date")
        events = cur.fetchall()
        cur.close()
        conn.close()
        return render_template("index.html", events=events)
    except Error as e:
        return render_template("index.html", events=[], db_error=str(e))


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/register/<int:event_id>", methods=["POST"])
def register(event_id):
    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    phone = request.form.get("phone", "").strip()

    if not name or not email or not phone:
        flash("Please complete all registration fields.", "error")
        return redirect(url_for("index"))

    try:
        conn = get_db()
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO registrations (event_id, name, email, phone) VALUES (%s, %s, %s, %s)",
            (event_id, name, email, phone)
        )
        conn.commit()
        cur.close()
        conn.close()
        flash("Registration submitted successfully!", "success")
    except Error:
        flash("Could not save registration. Please check the database setup.", "error")

    return redirect(url_for("index"))


@app.route("/admin/login", methods=["GET", "POST"])
def admin_login():
    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")

        if username == os.environ.get("ADMIN_USER", "admin") and password == os.environ.get("ADMIN_PASSWORD", "admin123"):
            session["admin"] = True
            return redirect(url_for("admin_dashboard"))

        flash("Incorrect username or password.", "error")

    return render_template("admin_login.html")


@app.route("/admin/logout")
def admin_logout():
    session.clear()
    return redirect(url_for("index"))


@app.route("/admin")
@admin_required
def admin_dashboard():
    conn = get_db()
    cur = conn.cursor(dictionary=True)

    cur.execute("""
        SELECT e.id, e.title, e.event_date, e.location, e.category,
               COUNT(r.id) AS registrations
        FROM events e
        LEFT JOIN registrations r ON e.id = r.event_id
        GROUP BY e.id, e.title, e.event_date, e.location, e.category
        ORDER BY e.event_date
    """)

    events = cur.fetchall()

    cur.execute("""
        SELECT r.id, r.name, r.email, r.phone, r.created_at, e.title AS event_title
        FROM registrations r JOIN events e ON r.event_id = e.id
        ORDER BY r.created_at DESC
    """)

    registrations = cur.fetchall()

    cur.close()
    conn.close()

    return render_template("admin.html", events=events, registrations=registrations)


@app.route("/admin/events/add", methods=["POST"])
@admin_required
def add_event():
    title = request.form.get("title", "").strip()
    description = request.form.get("description", "").strip()
    event_date = request.form.get("event_date", "")
    location = request.form.get("location", "").strip()
    category = request.form.get("category", "").strip()
    image_url = request.form.get("image_url", "").strip()

    if not all([title, description, event_date, location, category]):
        flash("Please complete all event fields.", "error")
        return redirect(url_for("admin_dashboard"))

    conn = get_db()
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO events (title, description, event_date, location, category, image_url) VALUES (%s,%s,%s,%s,%s,%s)",
        (title, description, event_date, location, category, image_url)
    )

    conn.commit()
    cur.close()
    conn.close()

    flash("Event added.", "success")
    return redirect(url_for("admin_dashboard"))


@app.route("/admin/events/delete/<int:event_id>", methods=["POST"])
@admin_required
def delete_event(event_id):
    conn = get_db()
    cur = conn.cursor()

    cur.execute("DELETE FROM events WHERE id = %s", (event_id,))

    conn.commit()
    cur.close()
    conn.close()

    flash("Event deleted.", "success")
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)