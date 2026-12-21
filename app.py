import os
import sqlite3
from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/")
def index():
    return "<h1>Вітаємо у Flask!</h1>"


@app.route("/info")
def info():
    return "Це інформаційний маршрут Flask.", 200, {
        "Content-Type": "text/plain; charset=utf-8"
    }


@app.route("/hello/<name>")
def hello(name):
    return render_template("hello.html.j2", name=name)


@app.get("/hello2")
def hello2():
    name = request.args.get("name", "Гість")
    return render_template("hello.html.j2", name=name)


@app.get("/students")
def students():
    db_path = os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..", "points – копія.db")
    )
    con = sqlite3.connect(db_path)
    rows = con.execute("SELECT id, name FROM student").fetchall()
    con.close()
    return render_template("students.html.j2", students=rows)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)