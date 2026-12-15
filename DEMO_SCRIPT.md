# ChatGPT Review Analysis — Video Demo Script (Simple English)

**Use this as a guide, not as a claim of results. Replace bracketed items with your real outputs after running the project.**

## 1. Introduction and problem statement
Hello everyone. My name is Satya Narayana. Today I am presenting my Python project, ChatGPT Review Analysis.

The objective is to analyze customer reviews of ChatGPT and understand user satisfaction, positive feedback, and critical feedback. The main questions are: What sentiment do users express? How subjective are their opinions? What features or topics do users praise or criticize most often?

## 2. Dataset and preparation
I loaded the review dataset into Python using pandas and inspected the rows, columns, and missing values. I standardized the column names and identified the review text, rating, and date columns where available.

I converted ratings to numeric values and dates to date format. I cleaned review text by converting it to lowercase, removing URLs and unnecessary symbols, and handling empty reviews. Empty text rows were excluded because they cannot provide meaningful sentiment scores.

## 3. Exploratory data analysis
I explored the dataset to understand its structure and quality. I checked the number of usable reviews and the missing values. I then used charts to examine sentiment distribution, polarity scores, subjectivity scores, and ratings where available.

In my dataset, there are [number] usable reviews. The initial analysis showed [insert a verified pattern from your chart].

## 4. Analytical method
For sentiment analysis, I used TextBlob, a Python natural-language-processing library. It calculates polarity from negative to positive and subjectivity from more objective to more subjective.

I classified reviews with polarity above 0.05 as positive, below -0.05 as negative, and the remaining reviews as neutral. These thresholds provide a simple baseline and can be adjusted.

I also used CountVectorizer to extract frequently occurring words and two-word phrases from positive and negative reviews. This helps identify common topics in each group.

## 5. Results and insights
The sentiment chart shows that [insert positive, neutral, and negative review counts or percentages].

The subjectivity chart indicates [insert a verified observation]. The positive keyword chart highlights terms such as [insert actual terms]. The negative keyword chart highlights [insert actual terms].

These patterns can help product teams understand what users appreciate and what issues may need further investigation. Frequent terms show common topics, but they do not prove the cause of satisfaction or dissatisfaction.

## 6. Limitations and recommendations
This project uses a lexicon-based sentiment method. It may not correctly understand sarcasm, slang, mixed opinions, or context-specific language. Therefore, the scores should be treated as an initial analysis rather than perfect labels.

I recommend reviewing representative positive and negative comments, comparing sentiment with ratings where available, and improving the analysis with a domain-specific model in future work.

## 7. Code and conclusion
The Python workflow is organized into data loading, cleaning, sentiment scoring, categorization, keyword extraction, and visualization. The script exports processed data, summary tables, and charts into the outputs folder.

To conclude, this project demonstrates how Python and NLP can turn customer review text into structured sentiment summaries and useful insights.

Thank you.
