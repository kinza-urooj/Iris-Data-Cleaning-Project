import pandas as pd

# Step 1: Load Dataset
df = pd.read_csv("iris.csv")

print("Dataset Loaded Successfully!")
print(df.head())

# Step 2: Dataset Overview
print("\nDataset Shape:")
print(df.shape)

print("\nDataset Information:")
df.info()

print("\nStatistical Summary:")
print(df.describe())

# Step 3: Check Missing Values
print("\nMissing Values:")
print(df.isnull().sum())

# Step 4: Fill Missing Numeric Values
numeric_columns = df.select_dtypes(include="number").columns

for column in numeric_columns:
    df[column] = df[column].fillna(df[column].median())

# Step 5: Remove Duplicate Rows
print("\nDuplicates Before Cleaning:")
print(df.duplicated().sum())

df = df.drop_duplicates()

# Step 6: Remove Id Column
if "Id" in df.columns:
    df = df.drop("Id", axis=1)

# Step 7: Clean Column Names
df.columns = df.columns.str.strip().str.lower()

# Step 8: Convert Measurements to Numeric
measurement_columns = [
    "sepallengthcm",
    "sepalwidthcm",
    "petallengthcm",
    "petalwidthcm"
]

for column in measurement_columns:
    if column in df.columns:
        df[column] = pd.to_numeric(df[column], errors="coerce")
        df[column] = df[column].fillna(df[column].median())

# Step 9: Clean Species Names
df["species"] = df["species"].astype(str).str.strip().str.lower()

# Step 10: Detect Outliers
print("\nOutlier Analysis:")

for column in measurement_columns:

    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)
    IQR = Q3 - Q1

    lower_limit = Q1 - 1.5 * IQR
    upper_limit = Q3 + 1.5 * IQR

    outliers = df[
        (df[column] < lower_limit) |
        (df[column] > upper_limit)
    ]

    print(column, "Outliers:", len(outliers))

# Step 11: Final Checks
print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

print("\nDuplicates After Cleaning:")
print(df.duplicated().sum())

print("\nFinal Shape:")
print(df.shape)

print("\nCleaned Dataset:")
print(df.head())

# Step 12: Save Cleaned Dataset
df.to_csv("iris_cleaned.csv", index=False)

print("\nCleaning Completed Successfully!")
print("File saved as iris_cleaned.csv")
# Step 12: Save Cleaned Dataset

# Save as CSV
df.to_csv("iris_cleaned.csv", index=False)

# Save as JSON
df.to_json("iris_cleaned.json", orient="records", indent=4)

print("\nCleaned Dataset Saved Successfully!")
print("CSV file: iris_cleaned.csv")
print("JSON file: iris_cleaned.json")