
import joblib

# Load the saved model and TF-IDF vectorizer
saved_data = joblib.load("models/phishing_detector.pkl")

model = saved_data["model"]
tfidf = saved_data["tfidf"]

print("PHISHING EMAIL DETECTOR")
print("-----------------------")

# Get email from user
email = input("\nPaste your email here: ")

# Convert email into numerical features
email_features = tfidf.transform([email])

# Predict email category
prediction = model.predict(email_features)

print("\nPrediction:", prediction[0])
