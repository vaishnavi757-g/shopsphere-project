from flask import Flask, render_template

app = Flask(__name__)
import sqlite3

def create_table():
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        email TEXT UNIQUE,
        password TEXT
    )
    """)

    conn.commit()
    conn.close()

create_table()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/product")
def product():
    return render_template("product.html")

@app.route("/cart")
def cart():
    return render_template("cart.html")

@app.route("/phone")
def phone():
    return render_template("phone.html")

@app.route("/laptop")
def laptop():
    return render_template("laptop.html")

@app.route("/watch")
def watch():
    return render_template("watch.html")
# 👇 Add the buy route here
@app.route("/buy")
def buy():
    return render_template("success.html")

@app.route("/login")
def login():
    return render_template("login.html")

@app.route("/register")
def register():
    return render_template("register.html")

@app.route("/checkout")
def checkout():
    return render_template("checkout.html")

@app.route("/payment")
def payment():
    return render_template("payment.html")

# 👇 Keep this at the end
if __name__ == "__main__":
    app.run(debug=True)