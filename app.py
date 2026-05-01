from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

def get_db_connection():
    conn = sqlite3.connect("studdents.db")
    conn.row_factory = sqlite3.Row

    return conn

@app.route("/")
def index():
    conn = get_db_connection()

    students = conn.execute(
        "SELECT * FROM students"
    ).fetchall()
    conn.close()

    return render_template(
        "index.html",
        students = students
    )

@app.route("/add", methods = ("GET", "POST"))
def add():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        department = request.form["department"]
        cgpa = request.form["cgpa"]

        conn = get_db_connection()

        conn.execute(
            "INSERT INTO Students (name, email, department, cgpa) VALUES (?, ?, ?, ?)", (name, email, department, cgpa)
        )

        conn.commit()
        conn.close()

        return redirect("/")
    
    return render_template("add.html")

@app.route("/edit/<int:id>", methods=("GET", "POST"))
def edit(id):
    conn = get_db_connection()
    student = conn.execute(
        "SELECT * FROM students WHERE id = ?",
        (id,)
    ).fetchone()

    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        department = request.form["department"]
        cgpa = request.form["cgpa"]

        conn.execute(
            "UPDATE students SET name=?, email=?, department=?, cgpa=? WHERE id=?",
            (name, email, department, cgpa, id)
        )
        conn.commit()
        conn.close()

        return redirect("/")

    conn.close()
    return render_template("edit.html", student=student)

@app.route("/average")
def average():
    conn = get_db_connection()
    result = conn.execute(
        "SELECT AVG(cgpa) as avg_cgpa FROM students"
    ).fetchone()
    conn.close()
    return render_template("result.html", value=result["avg_cgpa"], title="Average CGPA")

@app.route("/Highest")
def highest():
    conn = get_db_connection()
    student = conn.execute(
        "SELECT * FROM students ORDER BY cgpa DESC"
    ).fetchone()
    conn.close()
    return render_template("result.html",student=student, title="Highest CGPA")

@app.route("/lowest")
def lowest():
    conn = get_db_connection()
    student = conn.execute(
        "SELECT * FROM students ORDER BY cgpa ASC"
    ).fetchone()
    conn.close()
    return render_template("result.html",student=student,title="Lowest CGPA")


if __name__ == "__main__":
  app.run(debug=True)