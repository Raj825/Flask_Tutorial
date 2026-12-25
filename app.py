from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "This is home page"

@app.route("/users")
def users():
    return "Welcome to user page"

# Dynamic routing

@app.route("/user/<name>")
def user(name):
    return f"Hello {name}"

# Multiple dynamic parameters

@app.route("/student/<name>/<course>")
def student(name, course):
    return f"{name} is learning {course}"


if __name__ == "__main__":
    app.run(debug=True)