from flask import Flask, render_template, request
from model import predict_sentiment_with_confidence
from database import save_result, get_last_predictions

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    percentages = {"Positive": 0, "Neutral": 0, "Negative": 0}
    history = get_last_predictions()
    message = None

    if request.method == "POST":
        tweet = request.form.get("tweet", "").strip()
        company = request.form.get("company", "").strip()

        if not tweet and not company:
            message = "Please enter a tweet or select a company."
            return render_template(
                "index.html",
                result=result,
                percentages=percentages,
                history=history,
                message=message
            )

        text_to_analyze = tweet if tweet else company

        result, percentages = predict_sentiment_with_confidence(text_to_analyze)

        save_result(
            text_to_analyze,
            result.lower(),
            percentages["Positive"],
            percentages["Neutral"],
            percentages["Negative"]
        )

        history = get_last_predictions()

    return render_template(
        "index.html",
        result=result,
        percentages=percentages,
        history=history,
        message=message
    )

if __name__ == "__main__":
    app.run(debug=True)