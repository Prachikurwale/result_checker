from flask import Flask, render_template, request
import os

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    result = ""
    if request.method == "POST":
        name = request.form["name"]
        marks = int(request.form["marks"])

        if marks >= 40:
            result = f"Congratulations {name}, you Passed "
        else:
            result = f"Sorry {name}, you Failed "

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)