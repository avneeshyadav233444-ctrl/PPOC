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


def preprocess(text):
    text = text.lower()                              
    text = text.translate(str.maketrans('', '', string.punctuation))  
    tokens = text.split()                                  
    return tokens


print("QUESTION 1(a) - Preprocessing")
print()
for c in comments:
    print(f"Original : {c}")
    print(f"Tokens   : {preprocess(c)}\n")


print()
print("QUESTION 1(b) - VADER Compound Scores (original text)")
print()
for c in comments:
    score = analyzer.polarity_scores(c)['compound']
    print(f"Comment: {c}\nCompound Score: {score}\n")