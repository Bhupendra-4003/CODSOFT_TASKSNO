"""
TASK 1: DATA CLEANING & PREPROCESSING
Codsoft Data Analytics Internship
"""

import pandas as pd
import numpy as np
from datetime import datetime
import os

# ============================================================================
# STEP 1: IMPORT AND INSPECT THE DATASET
# ============================================================================

print("=" * 80)
print("STEP 1: IMPORTING AND INSPECTING THE DATASET")
print("=" * 80)

# If you have your own dataset, replace 'data.csv' with your file path
# For demonstration, we'll create a sample dataset with common issues
np.random.seed(42)

# Create sample dataset with data quality issues
sample_data = {
    'customer_id': [1001, 1002, 1003, 1004, 1005, 1006, 1007, 1008, 1009, 1010, 1002, 1011],
    'customer_name': ['John Doe', 'Jane Smith', 'Bob Johnson', None, 'Alice Brown', 'Charlie Davis', 'Eva Wilson', 'Frank Miller', 'Grace Lee', 'Henry Taylor', 'Jane Smith', 'Ivy Chen'],
    'email': ['john@email.com', 'jane@email.com', 'bob@email.com', 'david@email.com', None, 'charlie@email', 'eva@email.com', 'frank@email.com', 'grace@email.com', 'henry@email.com', 'jane@email.com', 'ivy@email.com'],
    'age': [28, 35, 42, 31, 26, None, 38, 45, 29, 33, 35, 27],
    'salary': [50000, 65000, 75000, 60000, 55000, 70000, 'N/A', 80000, 52000, 68000, 65000, 58000],
    'purchase_amount': [1000, 1500, 2000, None, 1200, 1800, 1600, 2200, 950, 1100, 1500, 1300],
    'purchase_date': ['2024-01-15', '2024-01-20', '2024-01-22', '2024-01-25', '2024-02-01', '2024-02-05', '2024-02-10', '2024-02-15', 'Invalid Date', '2024-02-28', '2024-01-20', '2024-03-05'],
    'department': ['Sales', 'Marketing', 'IT', 'Sales', 'HR', 'IT', 'Sales', 'Marketing', 'HR', 'IT', 'Marketing', 'Sales']
}

df = pd.DataFrame(sample_data)

# Save the raw data
df.to_csv('/mnt/user-data/outputs/raw_dataset.csv', index=False)
print("\n✓ Dataset imported successfully!")
print(f"\nDataset shape: {df.shape[0]} rows × {df.shape[1]} columns")
print("\n--- First few rows ---")
print(df.head())

# ============================================================================
# STEP 2: INSPECT DATASET STRUCTURE
# ============================================================================

print("\n" + "=" * 80)
print("STEP 2: INSPECTING DATASET STRUCTURE")
print("=" * 80)

print("\n--- Data Types ---")
print(df.dtypes)

print("\n--- Dataset Info ---")
print(df.info())

print("\n--- Statistical Summary ---")
print(df.describe(include='all'))

# ============================================================================
# STEP 3: IDENTIFY DATA QUALITY ISSUES
# ============================================================================

print("\n" + "=" * 80)
print("STEP 3: IDENTIFYING DATA QUALITY ISSUES")
print("=" * 80)

# Missing Values
print("\n--- Missing Values ---")
missing_values = df.isnull().sum()
missing_percentage = (df.isnull().sum() / len(df)) * 100
missing_df = pd.DataFrame({
    'Column': missing_values.index,
    'Missing_Count': missing_values.values,
    'Percentage': missing_percentage.values
})
print(missing_df)

# Duplicate Records
print("\n--- Duplicate Records ---")
duplicates = df.duplicated().sum()
print(f"Total duplicate rows: {duplicates}")
if duplicates > 0:
    print("\nDuplicate records:")
    print(df[df.duplicated(keep=False)].sort_values(by=list(df.columns)))

# Inconsistent Data Entries
print("\n--- Inconsistent Data Entries ---")
print(f"Salary column contains non-numeric values: {df['salary'].dtype == 'object'}")
print(f"Email format issues detected: {df['email'].str.contains('@', na=False).sum()} valid emails")
print(f"Invalid dates in purchase_date: {df['purchase_date'].str.match(r'\\d{4}-\\d{2}-\\d{2}').sum()} valid dates")

# ============================================================================
# STEP 4: CLEAN THE DATASET
# ============================================================================

print("\n" + "=" * 80)
print("STEP 4: CLEANING THE DATASET")
print("=" * 80)

# Create a copy for cleaning
df_cleaned = df.copy()

# 4.1: Handle NULL/Missing Values
print("\n--- Handling Missing Values ---")

# For 'customer_name': Fill with 'Unknown'
df_cleaned['customer_name'] = df_cleaned['customer_name'].fillna('Unknown')
print(f"✓ Filled missing customer_name with 'Unknown'")

# For 'email': Fill with 'not_provided@email.com'
df_cleaned['email'] = df_cleaned['email'].fillna('not_provided@email.com')
print(f"✓ Filled missing emails")

# For 'age': Fill with median age
median_age = df_cleaned['age'].median()
df_cleaned['age'] = df_cleaned['age'].fillna(median_age)
print(f"✓ Filled missing age with median value: {median_age}")

# For 'purchase_amount': Fill with mean value
mean_purchase = df_cleaned['purchase_amount'].mean()
df_cleaned['purchase_amount'] = df_cleaned['purchase_amount'].fillna(mean_purchase)
print(f"✓ Filled missing purchase_amount with mean value: {mean_purchase:.2f}")

# 4.2: Remove Duplicate Records
print("\n--- Removing Duplicates ---")
initial_rows = len(df_cleaned)
df_cleaned = df_cleaned.drop_duplicates()
removed_duplicates = initial_rows - len(df_cleaned)
print(f"✓ Removed {removed_duplicates} duplicate record(s)")

# 4.3: Correct Data Types and Inconsistencies
print("\n--- Correcting Data Types & Inconsistencies ---")

# Fix 'salary' column - convert to numeric, removing 'N/A'
df_cleaned['salary'] = pd.to_numeric(df_cleaned['salary'], errors='coerce')
# Fill any NaN created by conversion with median
median_salary = df_cleaned['salary'].median()
df_cleaned['salary'] = df_cleaned['salary'].fillna(median_salary)
print(f"✓ Converted salary to numeric type")

# Fix 'purchase_date' - convert to datetime, handle invalid dates
df_cleaned['purchase_date'] = pd.to_datetime(df_cleaned['purchase_date'], errors='coerce')
# Fill invalid dates with the most common date
mode_date = df_cleaned['purchase_date'].mode()[0]
df_cleaned['purchase_date'] = df_cleaned['purchase_date'].fillna(mode_date)
print(f"✓ Converted purchase_date to datetime type")

# Ensure age is integer (convert to Int64 to handle NaN properly)
df_cleaned['age'] = df_cleaned['age'].astype('Int64')
print(f"✓ Converted age to integer type")

# 4.4: Validate email format (optional advanced step)
print("\n--- Validating Email Format ---")
valid_emails = df_cleaned['email'].str.contains(r'^[\w\.-]+@[\w\.-]+\.\w+$', na=False).sum()
print(f"✓ Valid emails: {valid_emails}/{len(df_cleaned)}")

# ============================================================================
# STEP 5: PREPARE DATA FOR FURTHER ANALYSIS
# ============================================================================

print("\n" + "=" * 80)
print("STEP 5: PREPARING DATA FOR ANALYSIS")
print("=" * 80)

# Basic transformations for analysis
df_cleaned['salary'] = df_cleaned['salary'].astype(float)
df_cleaned['purchase_amount'] = df_cleaned['purchase_amount'].astype(float)

# Add derived columns (optional)
df_cleaned['annual_purchase'] = df_cleaned['purchase_amount'] * 12
print(f"✓ Created derived column: annual_purchase")

# Sort by customer_id
df_cleaned = df_cleaned.sort_values(by='customer_id').reset_index(drop=True)
print(f"✓ Sorted data by customer_id")

print("\n--- Cleaned Dataset Summary ---")
print(f"Final shape: {df_cleaned.shape[0]} rows × {df_cleaned.shape[1]} columns")
print("\nCleaned data (first few rows):")
print(df_cleaned.head(10))

print("\n--- Final Data Types ---")
print(df_cleaned.dtypes)

print("\n--- Remaining Missing Values ---")
print(df_cleaned.isnull().sum())

# ============================================================================
# STEP 6: SAVE CLEANED DATASET (BONUS)
# ============================================================================

print("\n" + "=" * 80)
print("STEP 6: SAVING CLEANED DATASET")
print("=" * 80)

# Save as CSV
cleaned_csv_path = '/mnt/user-data/outputs/cleaned_dataset.csv'
df_cleaned.to_csv(cleaned_csv_path, index=False)
print(f"✓ Cleaned dataset saved to: {cleaned_csv_path}")

# Also save as Excel for better formatting (optional)
try:
    cleaned_excel_path = '/mnt/user-data/outputs/cleaned_dataset.xlsx'
    df_cleaned.to_excel(cleaned_excel_path, index=False, sheet_name='Cleaned Data')
    print(f"✓ Cleaned dataset also saved as Excel: {cleaned_excel_path}")
except ImportError:
    print("(Excel export requires openpyxl library)")

# ============================================================================
# SUMMARY REPORT
# ============================================================================

print("\n" + "=" * 80)
print("CLEANING SUMMARY REPORT")
print("=" * 80)
print(f"\nBefore Cleaning: {df.shape[0]} rows × {df.shape[1]} columns")
print(f"After Cleaning:  {df_cleaned.shape[0]} rows × {df_cleaned.shape[1]} columns")
print(f"\nRecords Removed: {df.shape[0] - df_cleaned.shape[0]}")
print(f"\nData Quality Improvements:")
print(f"  ✓ Missing values handled")
print(f"  ✓ Duplicates removed")
print(f"  ✓ Data types corrected")
print(f"  ✓ Inconsistent entries fixed")
print(f"  ✓ Data ready for analysis")
print("\n" + "=" * 80)
