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

def get_compound_scores(comments):
    return [analyzer.polarity_scores(c)['compound'] for c in comments]

def average_score(scores):
    return sum(scores) / len(scores)

def approval_rating(avg_score):
    if avg_score >= 0.5:
        return "Strongly Approve"
    elif 0.05 <= avg_score < 0.5:
        return "Approve"
    elif -0.05 < avg_score < 0.05:
        return "Neutral"
    elif -0.5 < avg_score <= -0.05:
        return "Disapprove"
    else:  # avg_score <= -0.5
        return "Strongly Disapprove"

print()
print("QUESTION 2(d) - Full Pipeline")
print()

scores = get_compound_scores(comments)
avg = average_score(scores)
rating = approval_rating(avg)

print(f"Compound Scores : {scores}")
print(f"Average Score   : {avg:.4f}")
print(f"Approval Rating : {rating}")