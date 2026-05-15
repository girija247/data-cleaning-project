# 🧹 Data Cleaning Project

## 📌 Objective
The objective of this project is to clean, preprocess, and prepare raw customer transaction data for analysis. This includes identifying data quality issues and applying appropriate transformations to make the dataset analysis-ready.

---

## 📊 Dataset Description
The dataset contains customer information and transaction details such as:
- Customer ID
- Name
- Date of Birth
- City
- Purchase Date
- Purchase Amount

---

## ⚠️ Data Quality Issues Identified
During initial data exploration, the following issues were found:

- Missing values in `dob` and `city`
- Duplicate records in the dataset
- Inconsistent date formats (DD-MM-YYYY, YYYY-MM-DD, etc.)
- Extra spaces and inconsistent text formatting in `city`
- Potential outliers in purchase amount

---

## 🛠️ Data Cleaning Steps Performed

### 1. Handling Missing Values
- Filled missing `city` values with `"Unknown"`
- Replaced missing `dob` values using the most frequent value (mode)

### 2. Removing Duplicates
- Identified and removed duplicate rows to ensure data integrity

### 3. Standardizing Data Formats
- Converted all date columns (`dob`, `purchase_date`) into a consistent format
- Used `dayfirst=True` to correctly parse date values

### 4. Cleaning Text Data
- Converted all city names to lowercase
- Removed leading and trailing spaces

### 5. Feature Engineering
- Created a new column `age` from date of birth
- Created a new column `spending_category`:
  - High → amount > 500
  - Low → amount ≤ 500

---

## 📈 Data Visualization
Basic visualizations were created to understand the data:

- Spending Category Distribution (High vs Low)
- Customers Distribution by City

Charts are saved in the `data/` folder.

---

## 📂 Project Structure
