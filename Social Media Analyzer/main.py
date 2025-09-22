import os
import tweepy
from textblob import TextBlob
from flask import Flask, render_template, request

app = Flask(__name__)

API_KEY = "YOUR_API_KEY"
API_SECRET = "YOUR_API_SECRET"
ACCESS_TOKEN = "YOUR_ACCESS_TOKEN"
ACCESS_SECRET = "YOUR_ACCESS_SECRET"

# Authenticate with Tweepy
auth = tweepy.OAuthHandler(API_KEY, API_SECRET)
auth.set_access_token(ACCESS_TOKEN, ACCESS_SECRET)
api = tweepy.API(auth)

# Section 3: Sentiment Analysis Function
def analyze_sentiment(text):
    """Return polarity (-1 to 1) and sentiment label (positive/neutral/negative)."""
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity
    if polarity > 0.1:
        sentiment = "Positive 😀"
    elif polarity < -0.1:
        sentiment = "Negative 😞"
    else:
        sentiment = "Neutral 😐"
    return polarity, sentiment

# Section 4: Fetch User Tweets
def get_tweets(username, count=10):
    """Fetch recent tweets from a given username."""
    try:
        tweets = api.user_timeline(screen_name=username, count=count, tweet_mode="extended")
        tweet_data = []
        for tweet in tweets:
            polarity, sentiment = analyze_sentiment(tweet.full_text)
            tweet_data.append({
                "text": tweet.full_text,
                "polarity": round(polarity, 2),
                "sentiment": sentiment
            })
        return tweet_data
    except Exception as e:
        return [{"text": f"Error fetching tweets: {e}", "polarity": 0, "sentiment": "N/A"}]
# Section 5: Flask Routes
@app.route("/", methods=["GET", "POST"])
def home():
    tweets = []
    username = ""
    if request.method == "POST":
        username = request.form["username"]
        tweets = get_tweets(username, count=10)
    return render_template("index.html", tweets=tweets, username=username)
if __name__ == "__main__":
    app.run(debug=True)
