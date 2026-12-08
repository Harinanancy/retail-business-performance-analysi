
import pandas as pd

# Load the Superstore dataset
try:
    df = pd.read_csv(
        "01_Dataset/Sample - Superstore.csv",
        encoding="cp1252"
    )
except UnicodeDecodeError:
    df = pd.read_csv(
        "01_Dataset/Sample - Superstore.csv",
        encoding="latin1"
    )

print("Original dataset:")
print(df.head())

print("\nDataset size:")
print(df.shape)

# Remove extra spaces from column names
df.columns = df.columns.str.strip()

# Remove extra spaces from text values
for column in df.select_dtypes(include="object").columns:
    df[column] = df[column].str.strip()

# Check missing values
print("\nMissing values before cleaning:")
print(df.isnull().sum())

# Check duplicate records
print("\nDuplicate records:")
print(df.duplicated().sum())

# Remove exact duplicate records
df = df.drop_duplicates()

# Convert date columns
# Convert order and shipping dates
df["Order Date"] = pd.to_datetime(
    df["Order Date"], format="mixed", errors="coerce"
)

df["Ship Date"] = pd.to_datetime(
    df["Ship Date"], format="mixed", errors="coerce"
)
print("\nDate conversion check:")
print("Order Date missing:", df["Order Date"].isnull().sum())
print("Ship Date missing:", df["Ship Date"].isnull().sum())

# Convert sales-related columns into numbers
for column in ["Sales", "Quantity", "Discount", "Profit"]:
    df[column] = pd.to_numeric(
        df[column], errors="coerce"
    )

# Check missing values after cleaning
print("\nMissing values after cleaning:")
print(df.isnull().sum())

# Display cleaned dataset information
print("\nCleaned dataset size:")
print(df.shape)

# Save the cleaned dataset
df.to_csv(
    "01_Dataset/Cleaned_Superstore.csv",
    index=False
)

print("\nData cleaning completed!")
print("Cleaned dataset saved successfully.")
