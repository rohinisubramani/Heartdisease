import pandas as pd
import numpy as np

# Step 1: Load your original dataset
df = pd.read_csv("heart_data.csv")

# Step 2: Handle missing values
# Fill numeric missing values with median
numeric_cols = df.select_dtypes(include=[np.number]).columns
for col in numeric_cols:
    df[col].fillna(df[col].median(), inplace=True)

# Step 3: Encode binary categorical columns (Yes/No)
binary_cols = [
    "Smoking", "Family Heart Disease", "Diabetes",
    "High Blood Pressure", "Low HDL Cholesterol",
    "High LDL Cholesterol", "Heart Disease Status"
]
for col in binary_cols:
    df[col] = df[col].map({"Yes": 1, "No": 0})

# Step 4: Encode Gender
df["Gender"] = df["Gender"].map({"Male": 1, "Female": 0})

# Step 5: Encode ordinal columns
level_map = {"Low": 0, "Medium": 1, "High": 2}
ordinal_cols = ["Exercise Habits", "Alcohol Consumption", "Stress Level", "Sugar Consumption"]
for col in ordinal_cols:
    df[col] = df[col].map(level_map)

# Step 6: Save cleaned dataset
df.to_csv("heart_data_cleaned.csv", index=False)

print("✅ Cleaned dataset saved as 'heart_data_cleaned.csv'")
print(df.head())
