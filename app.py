from flask import Flask
from uuid import UUID

app = Flask(__name__)

@app.route("/")
def home():
    return "This is home page"


# URL converter

# integer converter
@app.route("/user/<int:id>")             
def user(id):
    return f"User id {id}"

# string converter : <string : name>

# float converter
@app.route("/price/<float:amount>")
def price(amount):
    return f"Price : {amount}"

# Path converter
@app.route("/files/<path:file_path>")
def files(file_path):
    return file_path

# UUID converter
@app.route("/student/<uuid:user_id>")
def student(user_id):
    return str(user_id)



if __name__ == "__main__":
    app.run(debug=True)