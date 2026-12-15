
import pandas as pd
from pathlib import Path

# Define project paths
input_file = Path("data/raw/Sample - Superstore.csv")
output_file = Path("data/processed/sales_cleaned.csv")

# Load original dataset
df = pd.read_csv(input_file, encoding="cp1252")

print("Dataset loaded successfully!")
print("Original dataset shape:", df.shape)

# Remove exact duplicate records
df = df.drop_duplicates()

# Remove unnecessary spaces from column names
df.columns = df.columns.str.strip()

# Clean text columns
for col in df.select_dtypes(include="object").columns:
    df[col] = df[col].str.strip()

# Convert date columns
df["Order Date"] = pd.to_datetime(
    df["Order Date"], errors="coerce"
)

df["Ship Date"] = pd.to_datetime(
    df["Ship Date"], errors="coerce"
)

# Create processed folder
output_file.parent.mkdir(parents=True, exist_ok=True)

# Save cleaned dataset
df.to_csv(output_file, index=False)

print("\nData cleaning completed!")
print("Final dataset shape:", df.shape)
print("Saved file:", output_file.resolve())
