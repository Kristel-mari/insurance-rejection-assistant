from flask import Flask, render_template, request
import joblib

app = Flask(__name__)

model = joblib.load("model/rejection_model.pkl")
solutions = joblib.load("model/solutions.pkl")

@app.route("/", methods=["GET", "POST"])
def home():
    prediction = None
    suggestion = None
    entered_text = ""

    if request.method == "POST":
        entered_text = request.form.get("rejection_text", "").strip()

        if entered_text:
            prediction = model.predict([entered_text])[0]
            suggestion = solutions.get(prediction, "No suggestion available.")

    return render_template(
        "index.html",
        prediction=prediction,
        suggestion=suggestion,
        entered_text=entered_text
    )

if __name__ == "__main__":
    app.run(debug=True)