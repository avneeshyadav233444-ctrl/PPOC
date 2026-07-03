import string
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

analyzer = SentimentIntensityAnalyzer()

comments = [
    "The New Roads Policy is AMAZING!!!",
    "i dont think the new tax rule helps anyone.",
    "The committee met on Tuesday to review the budget.",
    "Honestly, this healthcare reform is a disaster.",
    "Farmers finally got the support they deserve, great move!!"
]

def classify_sentiment(text):
    compound = analyzer.polarity_scores(text)['compound']
    if compound >= 0.05:
        return "Positive"
    elif compound <= -0.05:
        return "Negative"
    else:
        return "Neutral"


print()
print("QUESTION 3 - Per-Comment Classification")
print()
for c in comments:
    label = classify_sentiment(c)
    print(f"Comment: {c}\nLabel  : {label}\n")