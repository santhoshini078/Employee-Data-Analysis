
from flask import Flask, render_template, request
import pandas as pd
import os

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "Employee.csv")

# Load dataset
df = pd.read_csv(DATA_PATH)

# Convert LeaveOrNot into Yes / No
df["LeaveStatus"] = df["LeaveOrNot"].map({
    0: "No",
    1: "Yes"
})

@app.route("/", methods=["GET", "POST"])
def home():

    filters = {
        "education": "All",
        "joining_year": "All",
        "city": "All",
        "payment_tier": "All",
        "age_group": "All",
        "gender": "All",
        "ever_benched": "All",
        "leave": "All"
    }

    results = pd.DataFrame()
    show_results = False

    if request.method == "POST":

        show_results = True

        for key in filters:
            filters[key] = request.form.get(key, "All")

        # Start with the complete dataset
        results = df.copy()

        # Education filter
        if filters["education"] != "All":
            results = results[
                results["Education"] == filters["education"]
            ]

        # Joining Year filter
        if filters["joining_year"] != "All":
            results = results[
                results["JoiningYear"] == int(filters["joining_year"])
            ]

        # City filter
        if filters["city"] != "All":
            results = results[
                results["City"] == filters["city"]
            ]

        # Payment Tier filter
        if filters["payment_tier"] != "All":
            results = results[
                results["PaymentTier"] == int(filters["payment_tier"])
            ]

        # Age Group filter
        age_ranges = {
            "10-20": (10, 20),
            "20-30": (20, 30),
            "30-40": (30, 40),
            "40-50": (40, 50)
        }

        if filters["age_group"] != "All":
            low, high = age_ranges[filters["age_group"]]

            results = results[
                (results["Age"] >= low) &
                (results["Age"] < high)
            ]

        # Gender filter
        if filters["gender"] != "All":
            results = results[
                results["Gender"] == filters["gender"]
            ]

        # Ever Benched filter
        if filters["ever_benched"] != "All":
            results = results[
                results["EverBenched"] == filters["ever_benched"]
            ]

        # Leave filter
        if filters["leave"] != "All":
            results = results[
                results["LeaveStatus"] == filters["leave"]
            ]

    return render_template(
        "index.html",
        filters=filters,
        show_results=show_results,
        results=results,
        total=len(results),
        education_options=sorted(df["Education"].dropna().unique()),
        joining_year_options=sorted(df["JoiningYear"].dropna().unique()),
        city_options=sorted(df["City"].dropna().unique()),
        tier_options=sorted(df["PaymentTier"].dropna().unique()),
        gender_options=sorted(df["Gender"].dropna().unique())
    )


if __name__ == "__main__":
    app.run(debug=False)
