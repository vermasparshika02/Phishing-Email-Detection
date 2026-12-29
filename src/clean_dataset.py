
import pandas as pd

# Load the original dataset
file_path = r"data/raw/Phishing_Email.csv"
df = pd.read_csv(file_path)

print("Original shape:", df.shape)

# Remove the unnecessary index column
df = df.drop(columns=["Unnamed: 0"])

# Remove rows with missing email text
df = df.dropna(subset=["Email Text"])

# Remove emails containing only whitespace
df["Email Text"] = df["Email Text"].str.strip()
df = df[df["Email Text"] != ""]
# Remove the extremely large contaminated record
df = df[df["Email Text"].str.len() < 1_000_000]

print("\nCleaned shape:", df.shape)

print("\nMissing values:")
print(df.isnull().sum())

print("\nClass distribution:")
print(df["Email Type"].value_counts())
# Save cleaned dataset
output_path = r"data/processed/cleaned_emails.csv"
df.to_csv(output_path, index=False)

print("\nCleaned dataset saved successfully!")