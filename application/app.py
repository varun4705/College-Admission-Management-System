from flask import (
    Flask, render_template, request,
    redirect, url_for, session, flash
)

from database import create_database, get_connection
from werkzeug.security import generate_password_hash, check_password_hash
from functools import wraps
import re

app = Flask(__name__)

# Secret key for session management
app.secret_key = "college-admission-demo-secret-key"

# Initialize database
create_database()

# Available courses
COURSES = [
    "Computer Science Engineering",
    "Information Science Engineering",
    "Electronics and Communication",
    "Mechanical Engineering",
    "Civil Engineering",
    "Artificial Intelligence and Machine Learning"
]


# Admin login protection
def admin_required(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        if "admin" not in session:
            flash("Please login as admin first.", "error")
            return redirect(url_for("admin_login"))
        return func(*args, **kwargs)
    return wrapper


# Student login protection
def student_required(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        if "student_id" not in session:
            flash("Please login first.", "error")
            return redirect(url_for("login"))
        return func(*args, **kwargs)
    return wrapper


# Home page
@app.route("/")
def index():
    return render_template("index.html")


# Student registration
@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        if not name or not email or not password:
            flash("All fields are required.", "error")
            return redirect(url_for("register"))

        if not re.fullmatch(r"[A-Za-z ]{2,60}", name):
            flash("Enter a valid name.", "error")
            return redirect(url_for("register"))

        if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
            flash("Enter a valid email address.", "error")
            return redirect(url_for("register"))

        if len(password) < 6:
            flash("Password must contain at least 6 characters.", "error")
            return redirect(url_for("register"))

        conn = get_connection()

        try:
            conn.execute(
                "INSERT INTO students (name, email, password) VALUES (?, ?, ?)",
                (name, email, generate_password_hash(password))
            )
            conn.commit()
            flash("Registration successful! Please login.", "success")
            return redirect(url_for("login"))

        except Exception:
            flash("This email is already registered.", "error")
            return redirect(url_for("register"))

        finally:
            conn.close()

    return render_template("register.html")


# Student login
@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        conn = get_connection()

        student = conn.execute(
            "SELECT * FROM students WHERE email = ?",
            (email,)
        ).fetchone()

        conn.close()

        if student and check_password_hash(student["password"], password):
            session.clear()
            session["student_id"] = student["id"]
            session["student_name"] = student["name"]

            flash("Login successful!", "success")
            return redirect(url_for("dashboard"))

        flash("Invalid email or password.", "error")

    return render_template("login.html")


# Admission application
@app.route("/apply", methods=["GET", "POST"])
@student_required
def apply():

    if request.method == "POST":

        phone = request.form.get("phone", "").strip()
        dob = request.form.get("dob", "").strip()
        gender = request.form.get("gender", "").strip()
        course = request.form.get("course", "").strip()
        address = request.form.get("address", "").strip()

        try:
            marks = float(request.form.get("marks", ""))
        except ValueError:
            flash("Please enter valid marks.", "error")
            return redirect(url_for("apply"))

        if not all([phone, dob, gender, course, address]):
            flash("All fields are required.", "error")
            return redirect(url_for("apply"))

        if not re.fullmatch(r"[0-9]{10}", phone):
            flash("Phone number must contain exactly 10 digits.", "error")
            return redirect(url_for("apply"))

        if gender not in ["Male", "Female", "Other"]:
            flash("Please select a valid gender.", "error")
            return redirect(url_for("apply"))

        if course not in COURSES:
            flash("Please select a valid course.", "error")
            return redirect(url_for("apply"))

        if not 0 <= marks <= 100:
            flash("Marks must be between 0 and 100.", "error")
            return redirect(url_for("apply"))

        if len(address) < 5:
            flash("Please enter a valid address.", "error")
            return redirect(url_for("apply"))

        conn = get_connection()

        try:
            conn.execute("""
                INSERT INTO applications
                (student_id, phone, dob, gender, course, marks, address)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (
                session["student_id"],
                phone,
                dob,
                gender,
                course,
                marks,
                address
            ))

            conn.commit()
            flash("Admission application submitted successfully!", "success")
            return redirect(url_for("dashboard"))

        except Exception:
            flash("You have already submitted an application.", "error")
            return redirect(url_for("dashboard"))

        finally:
            conn.close()

    conn = get_connection()

    existing = conn.execute(
        "SELECT id FROM applications WHERE student_id = ?",
        (session["student_id"],)
    ).fetchone()

    conn.close()

    if existing:
        flash("You have already submitted your application.", "error")
        return redirect(url_for("dashboard"))

    return render_template("application.html", courses=COURSES)


# Student dashboard
@app.route("/dashboard")
@student_required
def dashboard():

    conn = get_connection()

    application = conn.execute(
        "SELECT * FROM applications WHERE student_id = ?",
        (session["student_id"],)
    ).fetchone()

    conn.close()

    return render_template(
        "dashboard.html",
        name=session["student_name"],
        application=application
    )


# Student logout
@app.route("/logout")
def logout():
    session.clear()
    flash("You have logged out.", "success")
    return redirect(url_for("index"))


# Admin login
@app.route("/admin-login", methods=["GET", "POST"])
def admin_login():

    if request.method == "POST":

        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        conn = get_connection()

        admin = conn.execute(
            "SELECT * FROM admins WHERE username = ?",
            (username,)
        ).fetchone()

        conn.close()

        if admin and check_password_hash(admin["password"], password):
            session.clear()
            session["admin"] = admin["username"]

            flash("Admin login successful!", "success")
            return redirect(url_for("admin_dashboard"))

        flash("Invalid admin credentials.", "error")

    return render_template("admin.html")


# Admin dashboard
@app.route("/admin-dashboard")
@admin_required
def admin_dashboard():

    conn = get_connection()

    applications = conn.execute("""
        SELECT applications.*, students.name, students.email
        FROM applications
        JOIN students ON applications.student_id = students.id
        ORDER BY applications.id DESC
    """).fetchall()

    conn.close()

    return render_template(
        "admin.html",
        applications=applications,
        logged_in=True
    )


# Admin approval or rejection
@app.route("/update-status/<int:application_id>", methods=["POST"])
@admin_required
def update_status(application_id):

    status = request.form.get("status", "")

    if status not in ["Approved", "Rejected"]:
        flash("Invalid application status.", "error")
        return redirect(url_for("admin_dashboard"))

    conn = get_connection()

    cursor = conn.execute(
        "UPDATE applications SET status = ? WHERE id = ?",
        (status, application_id)
    )

    conn.commit()
    conn.close()

    if cursor.rowcount == 0:
        flash("Application not found.", "error")
    else:
        flash(f"Application {status.lower()} successfully.", "success")

    return redirect(url_for("admin_dashboard"))


# Run application
if __name__ == "__main__":
    app.run(debug=True)