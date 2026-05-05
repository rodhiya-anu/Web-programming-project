from flask import Flask, render_template, request, redirect, session

app = Flask(__name__)
app.secret_key = "secret123"


# Temporary storage
users = []
items = []


# Home
@app.route('/')
def home():
    return render_template("index.html", items=items, user=session.get("user"))


# REGISTER
@app.route('/register', methods=['POST'])
def register():

    username = request.form['username']
    password = request.form['password']

    # check if user exists
    for u in users:
        if u["username"] == username:
            return "User already exists"

    users.append({
        "username": username,
        "password": password
    })

    return redirect('/')


# LOGIN
@app.route('/login', methods=['POST'])
def login():

    username = request.form['username']
    password = request.form['password']

    for u in users:
        if u["username"] == username and u["password"] == password:
            session["user"] = username
            return redirect('/')

    return "Invalid credentials"


# LOGOUT
@app.route('/logout')
def logout():
    session.pop("user", None)
    return redirect('/')


# ADD ITEM (only logged in users)
@app.route('/add', methods=['POST'])
def add_item():

    if "user" not in session:
        return "Login required"

    items.append({
        "title": request.form['title'],
        "description": request.form['description'],
        "item_type": request.form['type'],
        "user": session["user"]
    })

    return redirect('/')


if __name__ == "__main__":
    app.run(debug=True)