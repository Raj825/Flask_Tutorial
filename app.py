from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    
    return render_template("index.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/contact", methods=["GET","POST"])
def contact():
    name = ""
    email = ""
    message = ""
    if request.method == "POST":
        name = request.form.get("username")
        email = request.form.get("email")
        message = request.form.get("message")
   
    return render_template("contact.html", name=name,email=email,message=message)





if __name__ == "__main__":
    app.run(debug=True)