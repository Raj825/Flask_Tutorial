from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    name = "Mohit"
    course = "Flask"
    city = "Delhi"
    age = 22
    price = 500
    return render_template("index.html", 
                           name=name,
                           course=course,
                           city=city,
                           age=age,
                           price=price)

if __name__ == "__main__":
    app.run(debug=True)