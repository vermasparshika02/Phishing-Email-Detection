# Phishing Email Detection Using Machine Learning

## Project Overview
This project develops a machine learning-based application to classify email content as either Safe or Phishing.

It uses Natural Language Processing (NLP), TF-IDF feature extraction, and supervised machine learning algorithms to identify patterns associated with phishing emails.

## Technologies Used
- Python
- Pandas and NumPy
- Scikit-learn
- TF-IDF Vectorization
- Multinomial Naive Bayes
- Logistic Regression
- Matplotlib
- Streamlit

## Dataset
- 18,630 cleaned email records
- Two categories: Safe Email and Phishing Email
- Training/testing split: 80:20

## Project Workflow
1. Data inspection and cleaning
2. Exploratory Data Analysis (EDA)
3. Email text processing
4. TF-IDF feature extraction
5. Model training using Naive Bayes and Logistic Regression
6. Model evaluation using accuracy, precision, recall, F1-score and confusion matrix
7. Interactive prediction application using Streamlit

## Model Performance

| Metric | Naive Bayes | Logistic Regression |
|---|---:|---:|
| Accuracy | 95.17% | 97.10% |
| Phishing Precision | 96% | 95% |
| Phishing Recall | 91% | 98% |
| Phishing F1-score | 94% | 96% |

Logistic Regression achieved the best overall performance on the held-out test dataset.

## Application Features
- Email content input
- Safe and phishing classification
- Prediction probability breakdown
- Interactive Streamlit interface

## How to Run

Clone the repository:

```bash
git clone https://github.com/vermasparshika02/Phishing-Email-Detection.git
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application from the project root:

```bash
streamlit run app/streamlit_app.py
```

## Limitations
The model classifies email text based on patterns learned from its training dataset. It does not currently inspect sender authentication, URLs, attachments or email headers. Predictions should not be treated as a guarantee of email safety.

## Future Improvements
- Analyse suspicious URLs
- Include sender and email-header features
- Test on additional real-world email datasets
- Improve phishing recall and generalisation
- Explore additional classification algorithms

## Disclaimer
This project is developed for educational and cybersecurity research purposes. It is not a replacement for professional email security systems.
