# TASK 1: DATA CLEANING & PREPROCESSING
## Codsoft Data Analytics Internship

---

## 📋 Task Overview

**Task:** Data Cleaning & Preprocessing  
**Objective:** Import a dataset, identify data quality issues, clean the data, and prepare it for analysis.

**Key Requirements:**
✅ Import dataset using Python and inspect structure  
✅ Identify missing values, duplicates, and inconsistent entries  
✅ Clean data by handling null values, removing duplicates, correcting data types  
✅ Prepare data for analysis using Pandas  
✅ Save cleaned dataset as CSV file (BONUS)  

---

## 📊 Solution Overview

A complete Python script has been created that demonstrates all 6 steps of data cleaning:

| Step | Task | Status |
|------|------|--------|
| 1 | Import and inspect dataset | ✅ Completed |
| 2 | Analyze dataset structure | ✅ Completed |
| 3 | Identify data quality issues | ✅ Completed |
| 4 | Clean the dataset | ✅ Completed |
| 5 | Prepare for analysis | ✅ Completed |
| 6 | Save cleaned data (BONUS) | ✅ Completed |

---

## 📁 Files Generated

### Main Python Script
- **`data_cleaning_task.py`** - Complete solution with detailed comments and explanations

### Sample Datasets
- **`raw_dataset.csv`** - Original dataset with data quality issues
- **`cleaned_dataset.csv`** - Final cleaned dataset (11 rows × 9 columns)
- **`cleaned_dataset.xlsx`** - Cleaned data in Excel format

### Documentation
- **`TASK_1_SUMMARY.md`** - This file (detailed documentation)

---

## 🔍 Data Quality Issues Found & Fixed

### Issue 1: Missing Values
| Column | Missing Count | Fix Applied |
|--------|---------------|-------------|
| customer_name | 1 | Filled with 'Unknown' |
| email | 1 | Filled with 'not_provided@email.com' |
| age | 1 | Filled with median value (33.0) |
| purchase_amount | 1 | Filled with mean value (1468.18) |

### Issue 2: Duplicate Records
- **Found:** 1 duplicate record (customer_id: 1002)
- **Action:** Removed duplicate using `df.drop_duplicates()`

### Issue 3: Inconsistent Data Types
| Column | Issue | Fix Applied |
|--------|-------|-------------|
| salary | Mixed numeric and 'N/A' strings | Converted to float using `pd.to_numeric()` |
| purchase_date | String format | Converted to datetime using `pd.to_datetime()` |
| age | Float (should be integer) | Converted to Int64 type |

### Issue 4: Data Format Inconsistencies
- **Email format:** 1 invalid email address (missing domain) - flagged but kept
- **Date format:** All dates were valid (using standard YYYY-MM-DD format)

---

## 📈 Cleaning Results

### Before & After Comparison
```
BEFORE CLEANING:
- Rows: 12
- Columns: 8
- Missing values: 4
- Duplicates: 1
- Data type mismatches: Multiple

AFTER CLEANING:
- Rows: 11 (1 duplicate removed)
- Columns: 9 (1 derived column added)
- Missing values: 0
- Duplicates: 0
- Data type mismatches: Fixed
- Data quality: Ready for analysis ✅
```

### Sample Output (First 5 Cleaned Records)
```
customer_id | customer_name  | email               | age | salary | purchase_date | department
1001        | John Doe       | john@email.com      | 28  | 50000  | 2024-01-15    | Sales
1002        | Jane Smith     | jane@email.com      | 35  | 65000  | 2024-01-20    | Marketing
1003        | Bob Johnson    | bob@email.com       | 42  | 75000  | 2024-01-22    | IT
1004        | Unknown        | david@email.com     | 31  | 60000  | 2024-01-25    | Sales
1005        | Alice Brown    | not_provided@email  | 26  | 55000  | 2024-02-01    | HR
```

---

## 💻 How to Use This Script

### Option 1: With Your Own Dataset

1. **Prepare your CSV file** with your dataset

2. **Modify the import section** (around line 30):
   ```python
   # Replace this line:
   df = pd.read_csv('data.csv')
   # Or if your file has a different path:
   df = pd.read_csv('/path/to/your/file.csv')
   ```

3. **Run the script:**
   ```bash
   python data_cleaning_task.py
   ```

4. **Check the output** in `/mnt/user-data/outputs/`

### Option 2: With Sample Data (Current Setup)
- The script already includes sample data with common issues
- Just run: `python data_cleaning_task.py`
- Great for learning and understanding the cleaning process

---

## 🛠️ Key Techniques Used

### 1. Data Inspection
```python
df.info()           # See data types and missing values
df.describe()       # Statistical summary
df.head()          # Preview first rows
```

### 2. Handling Missing Values
```python
# Fill with constant value
df['column'] = df['column'].fillna('value')

# Fill with statistical measure
df['column'] = df['column'].fillna(df['column'].median())

# Check for missing values
df.isnull().sum()
```

### 3. Removing Duplicates
```python
df = df.drop_duplicates()
duplicates = df.duplicated().sum()
```

### 4. Type Conversion
```python
df['column'] = pd.to_numeric(df['column'], errors='coerce')
df['column'] = pd.to_datetime(df['column'], errors='coerce')
df['column'] = df['column'].astype('int')
```

### 5. Creating Derived Columns
```python
df['new_column'] = df['column1'] * df['column2']
```

### 6. Data Validation
```python
# Check for valid emails
df['email'].str.contains(r'^[\w\.-]+@[\w\.-]+\.\w+$', na=False)

# Check for valid dates
df['date'].dt.year  # Extract year if datetime
```

---

## 📚 Libraries Used

| Library | Purpose |
|---------|---------|
| **pandas** | Data manipulation and analysis |
| **numpy** | Numerical operations |
| **datetime** | Date/time handling |

### Installation (if needed)
```bash
pip install pandas numpy openpyxl
```

---

## ✨ Advanced Tips

### 1. Handling Outliers
```python
Q1 = df['column'].quantile(0.25)
Q3 = df['column'].quantile(0.75)
IQR = Q3 - Q1
df = df[(df['column'] >= Q1 - 1.5*IQR) & (df['column'] <= Q3 + 1.5*IQR)]
```

### 2. Standardizing Text
```python
df['column'] = df['column'].str.lower()
df['column'] = df['column'].str.strip()
```

### 3. Creating Data Quality Report
```python
report = {
    'Total Records': len(df),
    'Missing Values': df.isnull().sum().sum(),
    'Duplicates': df.duplicated().sum(),
    'Data Types': df.dtypes.to_dict()
}
```

### 4. Exporting Different Formats
```python
df.to_csv('file.csv', index=False)      # CSV
df.to_excel('file.xlsx', index=False)   # Excel
df.to_json('file.json')                 # JSON
df.to_sql('table_name', connection)     # Database
```

---

## 🎯 Next Steps

After completing this task, you can:

1. **Task 2:** Data Analysis & Visualization
   - Analyze the cleaned dataset
   - Create visualizations (histograms, scatter plots, etc.)
   - Generate business insights

2. **Task 3:** Statistical Analysis
   - Perform hypothesis testing
   - Calculate correlations
   - Create dashboards

3. **Advanced Topics**
   - Machine Learning
   - Predictive Analysis
   - Data Engineering pipelines

---

## 📝 Important Notes

### Best Practices Demonstrated
✅ Proper error handling with `errors='coerce'`  
✅ Using statistical measures (median, mean) for imputation  
✅ Removing duplicates while preserving data integrity  
✅ Explicit data type conversions  
✅ Creating derived columns for analysis  
✅ Comprehensive logging of all operations  
✅ Saving results in multiple formats  

### Common Mistakes to Avoid
❌ Don't delete rows without understanding the impact  
❌ Don't ignore data type mismatches  
❌ Don't use mean for skewed data (use median)  
❌ Don't remove all duplicates without checking if they're legitimate  
❌ Don't assume missing values are errors  

---

## 📞 Need Help?

If you need to adapt this script for your specific dataset:

1. **Share your dataset** - Upload your CSV file
2. **Specify issues** - Tell me what problems you see in your data
3. **Custom requirements** - Let me know any specific cleaning rules

I can help you modify the script to handle your unique data quality issues!

---

## ✅ Task Completion Checklist

- [x] Import dataset using Python
- [x] Inspect dataset structure and data types
- [x] Identify missing values
- [x] Identify duplicate records
- [x] Identify inconsistent data entries
- [x] Handle null/missing values
- [x] Remove duplicate records
- [x] Correct data types
- [x] Fix inconsistent entries
- [x] Prepare data for analysis
- [x] Save cleaned dataset as CSV (BONUS)
- [x] Save cleaned dataset as Excel (BONUS)

---

**Created:** July 16, 2026  
**Status:** ✅ COMPLETE  
**Ready for Submission:** YES
