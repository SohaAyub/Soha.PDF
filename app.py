print("========== NEW APP.PY IS RUNNING ==========")
from flask import Flask, render_template, request, send_from_directory, redirect, url_for, session
import os
import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash
from utils.converter import convert_word_to_pdf
app = Flask(__name__)
app.secret_key = "soha_pdf_secret_key"

# ============================
# FOLDERS
# ============================

UPLOAD_FOLDER = "uploads"
CONVERTED_FOLDER = "converted"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(CONVERTED_FOLDER, exist_ok=True)

# ============================
# HOME PAGE
# ============================

@app.route("/")
def home():
    return render_template("index.html")


# ============================
# SIGN UP
# ============================

@app.route("/signup", methods=["GET", "POST"])
def signup():

    if request.method == "POST":

        name = request.form["name"]
        email = request.form["email"]
        password = request.form["password"]
        confirm_password = request.form["confirm_password"]

        if password != confirm_password:

            return render_template(
                "signup.html",
                error="Passwords do not match."
            )

        conn = sqlite3.connect("database.db")
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM users WHERE email=?",
            (email,)
        )

        user = cursor.fetchone()

        if user:

            conn.close()

            return render_template(
                "signup.html",
                error="Email already exists."
            )

        hashed_password = generate_password_hash(password)

        cursor.execute(
            """
            INSERT INTO users(name,email,password)
            VALUES(?,?,?)
            """,
            (
                name,
                email,
                hashed_password
            )
        )

        conn.commit()
        conn.close()

        return render_template(
            "signup.html",
            success="Account created successfully!"
        )

    return render_template("signup.html")


# ============================
# LOGIN
# ============================

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form["email"].strip()
        password = request.form["password"]

        # Connect to database
        conn = sqlite3.connect("database.db")
        cursor = conn.cursor()

        # Find user by email
        cursor.execute(
            "SELECT id, name, email, password FROM users WHERE email=?",
            (email,)
        )

        user = cursor.fetchone()

        conn.close()

        # Check email and password
        if user is not None:

            if check_password_hash(user[3], password):

                # Save user in session
                session["user_id"] = user[0]
                session["user_name"] = user[1]

                return redirect(url_for("home"))

        # Login failed
        return render_template(
            "login.html",
            error="Invalid Email or Password."
        )

    # GET Request
    return render_template("login.html")


# ============================
# CONVERT WORD TO PDF
# ============================

@app.route("/convert", methods=["POST"])
def convert():

    if "word_file" not in request.files:

        return render_template(
            "index.html",
            error="Please select a Word file."
        )

    file = request.files["word_file"]

    if file.filename == "":

        return render_template(
            "index.html",
            error="Please select a Word file."
        )

    if not file.filename.lower().endswith((".doc", ".docx")):

        return render_template(
            "index.html",
            error="Only DOC and DOCX files are allowed."
        )

    try:

        input_path = os.path.join(
            UPLOAD_FOLDER,
            file.filename
        )

        file.save(input_path)

        pdf_filename = convert_word_to_pdf(
            input_path,
            CONVERTED_FOLDER
        )

        return render_template(
            "index.html",
            success=True,
            pdf_file=pdf_filename,
            filename=file.filename
        )

    except Exception as e:

        return render_template(
            "index.html",
            error=f"Conversion Failed: {e}"
        )
# ============================
# LOGOUT
# ============================

@app.route("/logout")
def logout():

    session.clear()

    return redirect(url_for("home"))

# ============================
# DOWNLOAD PDF
# ============================

@app.route("/download/<filename>")
def download(filename):

    return send_from_directory(
        CONVERTED_FOLDER,
        filename,
        as_attachment=True
    )


# ============================
# RUN APP
# ============================

if __name__ == "__main__":
    app.run(debug=True)