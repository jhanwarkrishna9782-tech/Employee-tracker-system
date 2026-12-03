from flask import Flask, render_template, request, redirect
import sqlite3, os

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

# DB (keep your existing code)
conn = sqlite3.connect("students.db")
c = conn.cursor()
c.execute("""
CREATE TABLE IF NOT EXISTS students(
id INTEGER PRIMARY KEY AUTOINCREMENT,
name TEXT,
branch TEXT,
skills TEXT,
email TEXT,
phone TEXT,
college TEXT,
year TEXT,
resume TEXT
)
""")
conn.commit()
conn.close()

# 🔥 HOME (Main page with options)
@app.route("/")
def home():
    return render_template("home.html")

# 🔥 INDEX (Direct student form page)
@app.route("/index")
def index():
    return render_template("index.html")

# 🔥 ABOUT PAGE
@app.route("/about")
def about():
    return render_template("about.html")

# STUDENT FLOW
@app.route("/student")
def student():
    return render_template("student.html")

@app.route("/add", methods=["POST"])
def add():
    data = request.form
    file = request.files["resume"]

    filename = file.filename
    file.save(os.path.join(app.config["UPLOAD_FOLDER"], filename))

    conn = sqlite3.connect("students.db")
    c = conn.cursor()

    c.execute("INSERT INTO students(name,branch,skills,email,phone,college,year,resume) VALUES (?,?,?,?,?,?,?,?)",
              (data["name"], data["branch"], data["skills"], data["email"], data["phone"], data["college"], data["year"], filename))

    conn.commit()
    conn.close()

    return redirect(f"/mydata/{data['phone']}")

@app.route("/mydata/<phone>")
def mydata(phone):
    conn = sqlite3.connect("students.db")
    c = conn.cursor()

    c.execute("SELECT * FROM students WHERE phone=?", (phone,))
    students = c.fetchall()

    conn.close()
    return render_template("mydata.html", students=students)

# OWNER
@app.route("/owner")
def owner():
    conn = sqlite3.connect("students.db")
    c = conn.cursor()

    c.execute("SELECT * FROM students")
    students = c.fetchall()

    conn.close()
    return render_template("owner.html", students=students)

@app.route("/delete/<int:id>")
def delete(id):
    conn = sqlite3.connect("students.db")
    c = conn.cursor()

    c.execute("DELETE FROM students WHERE id=?", (id,))
    conn.commit()
    conn.close()

    return redirect("/owner")

if __name__ == "__main__":
    app.run(debug=True)