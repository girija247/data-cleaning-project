# 📘 Data Dictionary

This document describes the structure, meaning, and business relevance of each column in the dataset.

---

## 🧾 Dataset Overview
The dataset contains customer transaction data including personal details, purchase activity, and derived insights after cleaning.

---

## 📊 Column Details

| Column Name | Data Type | Description | Example | Business Relevance |
|------------|----------|------------|---------|-------------------|
| customer_id | Integer | Unique identifier for each customer | 101 | Helps track individual customers and avoid duplication |
| name | String | Name of the customer | Anita | Used for identification and personalization |
| dob | Date | Customer’s date of birth | 1998-05-21 | Used to calculate age and understand demographics |
| city | String | City where customer resides | hyderabad | Helps in location-based analysis and targeting |
| purchase_date | Date | Date when purchase was made | 2024-01-10 | Useful for time-based sales analysis |
| amount | Float | Purchase amount | 250.0 | Key metric for revenue and spending behavior |
| age | Integer | Age of the customer (derived from DOB) | 27 | Helps in customer segmentation and analysis |
| spending_category | String | Categorized spending level | High / Low | Identifies high-value vs low-value customers |

---

## 🔧 Data Cleaning Notes

- Missing values in `dob` were filled using the most frequent value (mode)
- Missing values in `city` were replaced with "Unknown"
- Duplicate records were removed
- Date formats were standardized to a consistent format
- Text fields like `city` were cleaned (lowercase, trimmed spaces)

---

## 🚀 Feature Engineering

- **Age** was calculated using current year and date of birth
- **Spending Category** was created:
  - High → amount > 500
  - Low → amount ≤ 500

---

## ✅ Final Outcome

The dataset is now:
- Cleaned ✔️
- Structured ✔️
- Ready for analysis ✔️