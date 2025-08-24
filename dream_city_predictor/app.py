from flask import Flask, render_template, request
import pickle
import numpy as np

app = Flask(__name__)

# Load model and encoder
model = pickle.load(open("model.pkl", "rb"))
le_city = pickle.load(open("label_encoder.pkl", "rb"))

FIELDS = ["budget","tech","social","nature","workaholic","food","travel"]

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = [int(request.form[field]) for field in FIELDS]
    except Exception:
        return render_template("index.html", result="Please enter valid integers (1-10) for all fields.")
    prediction = model.predict(np.array([data]))[0]
    city = le_city.inverse_transform([prediction])[0]
    return render_template("index.html", result=f"\U0001F306 Your Dream City is: {city}")

if __name__ == "__main__":
    app.run(debug=True)