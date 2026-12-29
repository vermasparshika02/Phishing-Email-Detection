import joblib
import os
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, classification_report
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay
import matplotlib.pyplot as plt

# Load cleaned dataset
df = pd.read_csv("data/processed/cleaned_emails.csv")

# Input and output
X = df["Email Text"]
y = df["Email Type"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Convert email text into numerical features
tfidf = TfidfVectorizer(
    stop_words="english",
    max_features=5000
)

X_train_tfidf = tfidf.fit_transform(X_train)
X_test_tfidf = tfidf.transform(X_test)

print("Training feature shape:", X_train_tfidf.shape)
print("Testing feature shape:", X_test_tfidf.shape)

print("\nExample words learned by TF-IDF:")
print(tfidf.get_feature_names_out()[:20])

# Train the machine learning model
model = MultinomialNB()

model.fit(X_train_tfidf, y_train)

# Make predictions on testing data
y_pred = model.predict(X_test_tfidf)

# Evaluate the model
print("\nMODEL ACCURACY:")
print(accuracy_score(y_test, y_pred))

print("\nCLASSIFICATION REPORT:")
print(classification_report(y_test, y_pred))

# Train Logistic Regression model
lr_model = LogisticRegression(max_iter=1000)

lr_model.fit(X_train_tfidf, y_train)

# Make predictions
lr_pred = lr_model.predict(X_test_tfidf)

# Evaluate model
print("\nLOGISTIC REGRESSION ACCURACY:")
print(accuracy_score(y_test, lr_pred))

print("\nLOGISTIC REGRESSION REPORT:")
print(classification_report(y_test, lr_pred))

# Confusion matrix for Logistic Regression
cm = confusion_matrix(
    y_test,
    lr_pred,
    labels=["Phishing Email", "Safe Email"]
)

print("\nCONFUSION MATRIX:")
print(cm)

disp = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=["Phishing", "Safe"]
)

disp.plot(cmap="Blues")
plt.title("Logistic Regression - Confusion Matrix")
plt.show()
# Save the trained model and TF-IDF vectorizer

os.makedirs("models", exist_ok=True)

joblib.dump(
    {
        "model": lr_model,
        "tfidf": tfidf
    },
    "models/phishing_detector.pkl"
)

print("\nModel saved successfully!")