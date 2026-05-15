import pandas as pd
from datetime import datetime
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("../data/raw_dataset.csv")

print("Initial Data:\n", df)

# 1. Remove duplicates
df = df.drop_duplicates()

# 2. Convert dates (fixed with dayfirst=True)
df['dob'] = pd.to_datetime(df['dob'], errors='coerce', dayfirst=True)
df['purchase_date'] = pd.to_datetime(df['purchase_date'], errors='coerce', dayfirst=True)

# 3. Handle missing values
df['city'] = df['city'].fillna("Unknown")
df['dob'] = df['dob'].fillna(df['dob'].mode()[0])

# 4. Clean text
df['city'] = df['city'].str.lower().str.strip()

# 5. Feature Engineering - Age
current_year = datetime.now().year
df['age'] = current_year - df['dob'].dt.year

# 6. Spending category
df['spending_category'] = df['amount'].apply(
    lambda x: "High" if x > 500 else "Low"
)

# Show cleaned data
print("\nCleaned Data:\n", df)

# Save cleaned dataset
df.to_csv("../data/cleaned_dataset.csv", index=False)

print("\n✅ Cleaning complete! File saved as cleaned_dataset.csv")

# -------------------------------
# 📊 DATA VISUALIZATION
# -------------------------------

# 1. Spending Category Chart
df['spending_category'].value_counts().plot(kind='bar')
plt.title("Spending Category Distribution")
plt.xlabel("Category")
plt.ylabel("Count")
plt.savefig("../data/spending_chart.png")
plt.clf()

# 2. Customers by City Chart
df['city'].value_counts().plot(kind='bar')
plt.title("Customers by City")
plt.xlabel("City")
plt.ylabel("Count")
plt.savefig("../data/city_chart.png")
plt.clf()

print("📊 Charts saved in data folder!")