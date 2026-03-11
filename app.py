from flask import Flask, render_template, request
import joblib
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import io
import base64
import os
import traceback
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
if GEMINI_API_KEY:
    genai.configure(api_key=GEMINI_API_KEY)

app = Flask(__name__)

# Load trained model
model = joblib.load("startup_funding_model.pkl")

@app.route("/", methods=["GET", "POST"])
def index():
    prediction = None
    img = None
    insight = None

    if request.method == "POST":
        # ---------- INPUTS ----------
        amount = float(request.form["amount"])
        top_city = int(request.form["top_city"])

        # Model input (2 features only)
        data = np.array([[amount, top_city]])

        # Prediction
        pred = model.predict(data)[0]

        # Probability
        proba = model.predict_proba(data)[0]
        low_prob = round(proba[0] * 100, 2)
        high_prob = round(proba[1] * 100, 2)

        # Prediction text
        if pred == 1:
            prediction = "🚀 High Value Funding"
        else:
            prediction = "⚠️ Low Value Funding"

        # ---------- GRAPH ----------
        plt.figure(figsize=(4,3))

        labels = ["Low Value", "High Value"]
        values = [low_prob, high_prob]
        colors = ["#ff4d4d", "#00c853"]

        plt.bar(labels, values, color=colors)
        plt.ylabel("Probability (%)")
        plt.ylim(0, 100)
        plt.title("Funding Prediction Confidence")

        plt.tight_layout()

        # Convert graph to image
        buffer = io.BytesIO()
        plt.savefig(buffer, format="png")
        buffer.seek(0)
        img = base64.b64encode(buffer.getvalue()).decode()
        plt.close()

        # ---------- AI INSIGHT ----------
        if GEMINI_API_KEY:
            try:
                genai_model = genai.GenerativeModel('gemini-2.5-flash')
                city_str = "in a top tier city" if top_city == 1 else "not in a top tier city"
                prompt = f"A startup in India is asking for funding of ${amount}. It is {city_str}. Our machine learning model predicts this as '{prediction}' with probabilities {low_prob}% low value and {high_prob}% high value. Give a very short 2-sentence encouraging insight or strategic advice to an investor."
                response = genai_model.generate_content(prompt)
                insight = response.text.replace('*', '').strip()
            except Exception as e:
                print(f"Gemini API Error: {e}")
                traceback.print_exc()
                insight = "Could not generate AI insight at this time due to an error."

    return render_template("index.html",
                           prediction=prediction,
                           img=img,
                           insight=insight)

if __name__ == "__main__":
    app.run(debug=True)
