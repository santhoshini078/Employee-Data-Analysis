from flask import Flask, render_template_string
import pandas as pd
import os

app = Flask(__name__)

@app.route("/")
def home():
    file_path = os.path.join(os.path.dirname(__file__), "Employee.csv")
    df = pd.read_csv(file_path)

    total = len(df)
    columns = list(df.columns)

    return render_template_string("""
    <html>
    <head>
        <title>Employee Data Analysis</title>
        <style>
            body {
                font-family: Arial;
                margin: 40px;
                background: #f4f6f9;
            }
            h1 { color: #243b55; }
            .card {
                background: white;
                padding: 20px;
                margin: 15px 0;
                border-radius: 10px;
            }
            table {
                background: white;
                border-collapse: collapse;
                width: 100%;
            }
            th, td {
                padding: 10px;
                border: 1px solid #ddd;
                text-align: left;
            }
            th {
                background: #243b55;
                color: white;
            }
        </style>
    </head>
    <body>
        <h1>Employee Data Analysis</h1>
        <div class="card">
            <h2>Total Employees: {{ total }}</h2>
            <h3>Dataset Columns</h3>
            <p>{{ columns }}</p>
        </div>
        <div class="card">
            <h2>Employee Dataset</h2>
            {{ table | safe }}
        </div>
    </body>
    </html>
    """, total=total, columns=columns,
         table=df.head(20).to_html(index=False))
