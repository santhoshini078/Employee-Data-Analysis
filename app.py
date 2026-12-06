from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Employee Data Analysis Website is Working!"
