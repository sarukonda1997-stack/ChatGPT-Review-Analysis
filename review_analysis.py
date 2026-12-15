"""ChatGPT review sentiment and keyword analysis.

Usage:
    python review_analysis.py path/to/reviews.csv

Expected review text column is 'review'. Common alternatives are detected.
Optional rating/date columns are detected when present.
"""
from pathlib import Path
import re
import sys
import pandas as pd
import matplotlib.pyplot as plt
from textblob import TextBlob
from sklearn.feature_extraction.text import CountVectorizer

OUT = Path("outputs")
OUT.mkdir(exist_ok=True)

def standardize_columns(df):
    df = df.copy()
    df.columns = [re.sub(r"[^a-z0-9]+", "_", str(c).strip().lower()).strip("_")
                  for c in df.columns]
    return df

def detect_column(columns, choices):
    for choice in choices:
        if choice in columns:
            return choice
    for col in columns:
        if any(choice in col for choice in choices):
            return col
    return None

def clean_text(value):
    if pd.isna(value):
        return ""
    value = str(value).lower()
    value = re.sub(r"https?://\S+|www\.\S+", " ", value)
    value = re.sub(r"[^a-z0-9\s']", " ", value)
    return re.sub(r"\s+", " ", value).strip()

def score_sentiment(text):
    if not text.strip():
        return pd.Series({"polarity": 0.0, "subjectivity": 0.0})
    score = TextBlob(text).sentiment
    return pd.Series({"polarity": score.polarity, "subjectivity": score.subjectivity})

def categorize(polarity):
    if polarity > 0.05:
        return "positive"
    if polarity < -0.05:
        return "negative"
    return "neutral"

def save_bar(series, title, filename, xlabel="Category", ylabel="Count"):
    ax = series.plot(kind="bar", figsize=(8, 5), title=title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    plt.tight_layout()
    plt.savefig(OUT / filename, dpi=160)
    plt.close()

def top_terms(texts, filename, title, n=15):
    texts = [t for t in texts if isinstance(t, str) and t.strip()]
    if not texts:
        print(f"Skipping {filename}: no matching reviews.")
        return pd.DataFrame(columns=["term", "frequency"])
    vectorizer = CountVectorizer(stop_words="english", ngram_range=(1, 2),
                                 max_features=5000, min_df=1)
    matrix = vectorizer.fit_transform(texts)
    counts = matrix.sum(axis=0).A1
    terms = pd.DataFrame({"term": vectorizer.get_feature_names_out(),
                          "frequency": counts})
    terms = terms.sort_values("frequency", ascending=False).head(n)
    terms.to_csv(OUT / filename.replace(".png", ".csv"), index=False)
    ax = terms.sort_values("frequency").plot(
        x="term", y="frequency", kind="barh", legend=False, figsize=(9, 6),
        title=title)
    ax.set_xlabel("Frequency")
    ax.set_ylabel("Term / phrase")
    plt.tight_layout()
    plt.savefig(OUT / filename, dpi=160)
    plt.close()
    return terms

def main():
    if len(sys.argv) < 2:
        print("Usage: python review_analysis.py path/to/reviews.csv")
        raise SystemExit(1)

    path = Path(sys.argv[1])
    if not path.exists():
        print(f"Dataset not found: {path}")
        raise SystemExit(1)

    df = pd.read_csv(path)
    df = standardize_columns(df)
    print("Dataset shape:", df.shape)
    print("Columns:", list(df.columns))
    print("Missing values before cleaning:\n", df.isna().sum())

    review_col = detect_column(df.columns, ["review", "content", "text", "comment", "feedback"])
    rating_col = detect_column(df.columns, ["rating", "score", "stars"])
    date_col = detect_column(df.columns, ["date", "created_at", "timestamp"])

    if not review_col:
        raise ValueError("Could not detect review text column. Rename it to 'review' and rerun.")

    df["review_clean"] = df[review_col].apply(clean_text)
    # Empty review text cannot be scored meaningfully; remove those rows.
    df = df[df["review_clean"].str.len() > 0].copy()

    if rating_col:
        df["rating_numeric"] = pd.to_numeric(df[rating_col], errors="coerce")
    if date_col:
        df["review_date"] = pd.to_datetime(df[date_col], errors="coerce")

    scores = df["review_clean"].apply(score_sentiment)
    df = pd.concat([df, scores], axis=1)
    df["sentiment"] = df["polarity"].apply(categorize)

    df.to_csv(OUT / "processed_reviews.csv", index=False)
    summary = df.groupby("sentiment").agg(
        review_count=("review_clean", "count"),
        mean_polarity=("polarity", "mean"),
        mean_subjectivity=("subjectivity", "mean")
    ).reset_index()
    summary.to_csv(OUT / "sentiment_summary.csv", index=False)

    save_bar(df["sentiment"].value_counts().reindex(
        ["positive", "neutral", "negative"], fill_value=0),
        "Review Sentiment Distribution", "sentiment_distribution.png")
    df["polarity"].hist(bins=25, figsize=(8, 5))
    plt.title("Sentiment Polarity Distribution")
    plt.xlabel("Polarity (-1 negative to +1 positive)")
    plt.ylabel("Review count")
    plt.tight_layout()
    plt.savefig(OUT / "polarity_histogram.png", dpi=160)
    plt.close()

    df["subjectivity"].hist(bins=25, figsize=(8, 5))
    plt.title("Review Subjectivity Distribution")
    plt.xlabel("Subjectivity (0 objective to 1 subjective)")
    plt.ylabel("Review count")
    plt.tight_layout()
    plt.savefig(OUT / "subjectivity_histogram.png", dpi=160)
    plt.close()

    if rating_col:
        rating_summary = df.groupby("sentiment")["rating_numeric"].mean().dropna()
        if not rating_summary.empty:
            save_bar(rating_summary, "Average User Rating by Sentiment",
                    "rating_by_sentiment.png", xlabel="Sentiment", ylabel="Average rating")

    top_terms(df.loc[df["sentiment"] == "positive", "review_clean"].tolist(),
              "positive_terms.png", "Frequent Terms in Positive Reviews")
    top_terms(df.loc[df["sentiment"] == "negative", "review_clean"].tolist(),
              "negative_terms.png", "Frequent Terms in Negative Reviews")

    print("\nSentiment summary:\n", summary.to_string(index=False))
    print("\nAnalysis complete. Check the outputs folder and use only verified findings.")

if __name__ == "__main__":
    main()
