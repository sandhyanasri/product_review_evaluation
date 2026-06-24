import random
import csv

# --------------------------------------
# CONFIGURATION
# --------------------------------------
TOTAL_RECORDS = 15000   # change to 50000 / 100000 if needed
OUTPUT_FILE = "reviews.csv"

# --------------------------------------
# SENTENCE TEMPLATES
# --------------------------------------

positive_phrases = [
    "excellent product",
    "very satisfied with the quality",
    "works perfectly",
    "highly recommended",
    "amazing performance",
    "great value for money",
    "superb build quality",
    "fast delivery and good packaging",
    "customer support was helpful",
    "worth every penny",
]

negative_phrases = [
    "very disappointed",
    "poor quality product",
    "does not work properly",
    "waste of money",
    "received a defective item",
    "terrible experience",
    "not recommended at all",
    "product stopped working",
    "bad packaging",
    "customer support was useless",
]

neutral_phrases = [
    "average product",
    "okay for the price",
    "nothing special",
    "works as expected",
    "neither good nor bad",
    "acceptable performance",
    "product is fine",
    "met my expectations",
    "standard quality",
    "no major issues",
]

contexts = [
    "for daily use",
    "after one week of usage",
    "after one month",
    "during regular operation",
    "for office work",
    "for home use",
    "compared to similar products",
    "based on my experience",
]

# --------------------------------------
# REVIEW GENERATOR
# --------------------------------------

def generate_review(sentiment):
    if sentiment == "Positive":
        phrase = random.choice(positive_phrases)
    elif sentiment == "Negative":
        phrase = random.choice(negative_phrases)
    else:
        phrase = random.choice(neutral_phrases)

    context = random.choice(contexts)

    return f"The product is {phrase} {context}."

# --------------------------------------
# DATASET CREATION
# --------------------------------------

with open(OUTPUT_FILE, mode="w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["review", "sentiment"])

    for _ in range(TOTAL_RECORDS):
        sentiment = random.choice(["Positive", "Negative", "Neutral"])
        review = generate_review(sentiment)
        writer.writerow([review, sentiment])

print(f"✅ Dataset created successfully: {OUTPUT_FILE}")
print(f"📊 Total records: {TOTAL_RECORDS}")
