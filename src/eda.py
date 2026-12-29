
import pandas as pd
import matplotlib.pyplot as plt

# Load cleaned dataset
df = pd.read_csv("data/processed/cleaned_emails.csv")

# Calculate email length
df["Email Length"] = df["Email Text"].apply(len)

# Calculate word count
df["Word Count"] = df["Email Text"].apply(
    lambda x: len(x.split())
)

# Email length statistics
print("\nEMAIL LENGTH STATISTICS:")
print(df.groupby("Email Type")["Email Length"].describe())

# Word count statistics
print("\nWORD COUNT STATISTICS:")
print(df.groupby("Email Type")["Word Count"].describe())

# Plot email length distribution
df.boxplot(
    column="Email Length",
    by="Email Type",
    showfliers=False
)

plt.title("Email Length by Email Type")
plt.suptitle("")
plt.xlabel("Email Type")
plt.ylabel("Number of Characters")
plt.tight_layout()
plt.show()


from collections import Counter
import re

# Function to extract words
def get_common_words(email_text):
    words = re.findall(r"\b[a-zA-Z]+\b", " ".join(email_text).lower())
    return Counter(words)

# Separate emails by category
phishing_emails = df[df["Email Type"] == "Phishing Email"]["Email Text"]
safe_emails = df[df["Email Type"] == "Safe Email"]["Email Text"]

# Count words in each category
phishing_words = Counter()
safe_words = Counter()

for email in phishing_emails:
    phishing_words.update(get_common_words(email))

for email in safe_emails:
    safe_words.update(get_common_words(email))

print("\nTOP 15 PHISHING WORDS:")
print(phishing_words.most_common(15))

print("\nTOP 15 SAFE EMAIL WORDS:")
print(safe_words.most_common(15))
