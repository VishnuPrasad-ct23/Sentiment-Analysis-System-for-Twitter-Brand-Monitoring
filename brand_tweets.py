from datetime import datetime, timedelta
import random

def get_dummy_brand_tweets():
    brands = [
        ("Apple", "@apple_official"),
        ("Google", "@google"),
        ("Amazon", "@amazon"),
        ("Microsoft", "@microsoft"),
        ("Tesla", "@tesla"),
        ("Nike", "@nike")
    ]

    texts = [
        "Absolutely loving the new update!",
        "Customer support could be better.",
        "The product quality feels premium.",
        "Not impressed with the recent changes.",
        "Works exactly as expected.",
        "Battery life is average.",
        "Great experience overall!",
        "Design looks clean and modern.",
        "Service was okay, nothing special.",
        "Pricing feels a bit high."
    ]

    tweets = []
    for _ in range(20):
        brand, username = random.choice(brands)
        tweets.append({
            "brand": brand,
            "username": username,
            "text": random.choice(texts),
            "timestamp": datetime.now() - timedelta(days=random.randint(0, 29))
        })

    return tweets