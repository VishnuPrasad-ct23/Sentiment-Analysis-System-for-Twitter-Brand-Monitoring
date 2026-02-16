from flask import Flask, render_template, request
from model import predict_sentiment_with_confidence
from database import save_result, get_last_predictions
from brand_tweets import get_dummy_brand_tweets

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    percentages = None
    history = get_last_predictions()
    active_tab = "home"

    # HOME FEED
    home_feed = []
    counts = {"Positive": 0, "Neutral": 0, "Negative": 0}

    for tweet in get_dummy_brand_tweets():
        sentiment, _ = predict_sentiment_with_confidence(tweet["text"])
        tweet["sentiment"] = sentiment
        home_feed.append(tweet)
        counts[sentiment] += 1

    total = sum(counts.values())
    home_percentages = {
        k: round((v / total) * 100, 2) if total else 0
        for k, v in counts.items()
    }

    # ANALYZE
    if request.method == "POST":
        tweet_text = request.form.get("tweet", "").strip()
        if tweet_text:
            result, percentages = predict_sentiment_with_confidence(tweet_text)
            save_result(
                tweet_text,
                result.lower(),
                percentages["Positive"],
                percentages["Neutral"],
                percentages["Negative"]
            )
            history = get_last_predictions()
            active_tab = "analyze"

    return render_template(
        "index.html",
        result=result,
        percentages=percentages,
        home_feed=home_feed,
        home_percentages=home_percentages,
        history=history,
        active_tab=active_tab
    )

if __name__ == "__main__":
    app.run(debug=True)