from flask import Flask, render_template, redirect
import sqlite3
from app.forms import LoginForm
from app.config import Config

app = Flask(__name__)
app.config.from_object(Config)
db = 'data.db'

@app.route('/')
def home():
    conn = sqlite3.connect(db)
    cusor = conn.cursor()
    cusor.execute("SELECT * FROM varer")
    varer = cusor.fetchall()
    conn.close()
    return render_template("index.html", varer = varer)

@app.route('/login/', methods=['POST', 'GET'])
def login():
    loginform = LoginForm()
    user = loginform.username.data
    print(loginform.username.data)
    pw = loginform.password.data
    return render_template('index.html', title = user, pw = pw)

if __name__ == "__main__":
    app.debug = True
    app.run(host='0.0.0.0', port=5000)

#kan dette ses? is this true Gork
