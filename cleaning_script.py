import pandas as pd

# Load dataset
df = pd.read_csv("data/Amazon Sale Report.csv", low_memory=False)

print("Original Shape:")
print(df.shape)

print("\nMissing Values:")
print(df.isnull().sum())

# Remove duplicate rows
df = df.drop_duplicates()

# Fill missing values
df = df.fillna("Unknown")

# Save cleaned dataset
df.to_csv("data/cleaned_data.csv", index=False)

print("\nCleaning Completed!")

print("\nCleaned Shape:")
print(df.shape)
