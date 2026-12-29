
import pandas as pd

file_path = r"C:\Users\samsung\Desktop\Phishing-Email-Detection\data\raw\Phishing_Email.csv"

df = pd.read_csv(file_path)

print("DATASET SHAPE:")
print(df.shape)

print("\nCOLUMN NAMES:")
print(df.columns.tolist())

print("\nFIRST 5 ROWS:")
print(df.head())

print("\nMISSING VALUES:")
print(df.isnull().sum())

print("\nDUPLICATE ROWS:")
print(df.duplicated().sum())

print("\nEMAIL TYPE DISTRIBUTION:")
print(df["Email Type"].value_counts())

print("\nEMAIL TYPE PERCENTAGES:")
print(df["Email Type"].value_counts(normalize=True) * 100)