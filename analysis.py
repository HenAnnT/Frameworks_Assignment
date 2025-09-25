# analysis.py

import pandas as pd

# -------------------------------
# 1. Load the dataset
# -------------------------------
print("Loading dataset...")
df = pd.read_csv("metadata.csv")

print("Original shape:", df.shape)

# -------------------------------
# 2. Create a smaller sample for testing
# -------------------------------
print("Creating a 50-row sample for faster testing...")
df_sample = df.sample(50, random_state=42)

# Save the sample
df_sample.to_csv("metadata_sample.csv", index=False)
print("Sample saved as metadata_sample.csv")

# -------------------------------
# 3. Clean the sample dataset
# -------------------------------
# Convert publish_time to datetime
df_sample["publish_time"] = pd.to_datetime(df_sample["publish_time"], errors="coerce")

# Extract year
df_sample["year"] = df_sample["publish_time"].dt.year

# Add abstract word count
df_sample["abstract_word_count"] = (
    df_sample["abstract"].astype(str).apply(lambda x: len(x.split()))
)

# -------------------------------
# 4. Save cleaned data
# -------------------------------
df_sample.to_csv("metadata_clean.csv", index=False)
print("Cleaned dataset saved as metadata_clean.csv")
