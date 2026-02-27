from flask import Flask, render_template, request, redirect, url_for, session 
import sqlite3

app = Flask(__name__)
app.secret_key = "supersecetkey" # Required for session management

@app.route("/")
def home():
    return render_template("register.html")

@app.route("/register", methods=["POST"])
def register():
        name = request.form["name"]
        email = request.form["email"]

        # Save user data to the database
        conn = sqlite3.connect("quiz.db")
        c = conn.cursor()
        c.execute("INSERT INTO users (name, email) VALUES (?, ?)", (name, email))
        conn.commit()
        conn.close()

        # Store user info in session
        session["name"] = name

        # Redirect to subject selection
        return redirect(url_for("subjects"))    

@app.route("/subjects")
def register():
    if "name" not in session:
        return redirect(url_for("home"))

#if user somehow opens subjects directly
name = session["name"]
    return render_template("subjects.html", name=name)
        