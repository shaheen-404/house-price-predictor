from flask import Flask, render_template, request
import pandas as pd
import joblib

app = Flask(__name__)

model = joblib.load("house_price_model.pkl")


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    data = {
        "OverallQual": int(request.form["OverallQual"]),
        "GrLivArea": float(request.form["GrLivArea"]),
        "GarageCars": int(request.form["GarageCars"]),
        "TotalBsmtSF": float(request.form["TotalBsmtSF"]),
        "FullBath": int(request.form["FullBath"]),
        "YearBuilt": int(request.form["YearBuilt"])
    }

    df = pd.DataFrame([data])

    for col in model.feature_names_in_:
        if col not in df.columns:
            df[col] = None

    df = df[model.feature_names_in_]

    prediction = model.predict(df)[0]

    return render_template(
        "index.html",
        prediction=round(prediction, 2)
    )


if __name__ == "__main__":
    app.run(debug=True)