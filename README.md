# ChatGPT Review Analysis — Sentiment & Text Mining

## Project overview
This Python project analyzes textual customer reviews of ChatGPT to understand user sentiment, subjectivity, and commonly praised or criticized aspects. It includes data preparation, sentiment scoring, sentiment categories, keyword frequency analysis, and visualizations.

## Main questions
- What overall sentiment do reviewers express?
- How strong or subjective are the opinions?
- Which terms and topics appear frequently in positive and negative reviews?
- How do sentiment scores relate to numeric user ratings, if ratings are included?

## Dataset
Place your review dataset in `data/` and update the filename below.
- Expected input: CSV file, such as `data/chatgpt_reviews.csv`
- Expected review column: `review` (the script also attempts to detect common alternatives)
- Optional rating column: `rating`
- Optional date column: `date`

**Important:** Use the dataset supplied for your course or a dataset you are permitted to use. Do not claim results until you have run the analysis on your actual data.

## Setup
```bash
python -m pip install -r requirements.txt
```

## Run
```bash
python review_analysis.py data/chatgpt_reviews.csv
```

The script creates processed data and charts under `outputs/`.

## Workflow
1. Load and inspect the dataset.
2. Standardize column names and identify review, rating, and date fields.
3. Handle missing reviews, convert ratings and dates where possible.
4. Score review polarity and subjectivity with TextBlob.
5. Classify reviews as positive, neutral, or negative using polarity thresholds.
6. Compare sentiment groups with ratings if ratings exist.
7. Extract frequent terms from positive and negative reviews.
8. Export processed data, summary tables, and charts.

## Output files
- `processed_reviews.csv` — cleaned reviews with polarity, subjectivity, and sentiment labels
- `sentiment_distribution.png` — sentiment category counts
- `polarity_histogram.png` — polarity score distribution
- `subjectivity_histogram.png` — subjectivity score distribution
- `rating_by_sentiment.png` — average rating by sentiment, when rating data is available
- `positive_terms.png` and `negative_terms.png` — common terms by sentiment
- `sentiment_summary.csv` — counts and average scores by sentiment

## Interpretation notes
- TextBlob polarity ranges from -1 (negative) to +1 (positive).
- TextBlob subjectivity ranges from 0 (more objective) to 1 (more subjective).
- This is a lexicon-based baseline, not a context-aware or domain-trained model. Sarcasm, mixed opinions, slang, and product-specific terms may be misclassified.
- Frequent words indicate mentions, not necessarily importance or causation. Review examples and context before making recommendations.

## Project demo
Present the problem, dataset, preprocessing, sentiment method, visualizations, verified findings, limitations, and recommendations. Use actual outputs from your run.

## Author
Satya Narayana
