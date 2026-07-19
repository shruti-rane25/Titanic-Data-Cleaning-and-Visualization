# ==========================================
# Data Cleaning and Visualization Project
# Dataset: Titanic Dataset
# Author: Shruti Rane
# ==========================================

# ==========================================
# Import Libraries
# ==========================================

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ==========================================
# Load Dataset
# ==========================================

df = pd.read_csv("dataset/titanic_data.csv")

# ==========================================
# Create a Copy of Dataset
# ==========================================

df_copy = df.copy()

# ==========================================
# Data Cleaning
# ==========================================

# Remove the 'deck' column because it contains too many missing values
df_copy = df_copy.drop(columns=["deck"])

# Fill missing values in 'age' using the median
median_age = df_copy["age"].median()
df_copy["age"] = df_copy["age"].fillna(median_age)

# Fill missing values in 'embarked' using the mode
mode_embarked = df_copy["embarked"].mode()[0]
df_copy["embarked"] = df_copy["embarked"].fillna(mode_embarked)

# ==========================================
# Dataset Summary
# ==========================================

print("=" * 50)
print("TITANIC DATASET SUMMARY")
print("=" * 50)

print(f"Total Passengers : {len(df_copy)}")
print(f"Total Features   : {df_copy.shape[1]}")
print(f"Average Age      : {df_copy['age'].mean():.2f}")
print(f"Median Age       : {df_copy['age'].median()}")
print(f"Survival Rate    : {df_copy['survived'].mean() * 100:.2f}%")

print("\nMissing Values After Cleaning:")
print(df_copy.isnull().sum())

# ==========================================
# Visualization 1: Age Distribution
# ==========================================

plt.figure(figsize=(8, 5))

sns.histplot(
    data=df_copy,
    x="age",
    bins=20,
    kde=True
)

plt.title("Age Distribution of Titanic Passengers")
plt.xlabel("Age")
plt.ylabel("Number of Passengers")

plt.savefig(
    "images/age_histogram.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# ==========================================
# Visualization 2: Age Box Plot
# ==========================================

plt.figure(figsize=(8, 5))

sns.boxplot(
    x=df_copy["age"]
)

plt.title("Box Plot of Passenger Age")
plt.xlabel("Age")

plt.savefig(
    "images/age_boxplot.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# ==========================================
# Visualization 3: Survival Count
# ==========================================

plt.figure(figsize=(6, 4))

sns.countplot(
    data=df_copy,
    x="survived"
)

plt.title("Survival Count of Titanic Passengers")
plt.xlabel("Survived")
plt.ylabel("Number of Passengers")

plt.savefig(
    "images/survival_count.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# ==========================================
# Visualization 4: Survival by Gender
# ==========================================

plt.figure(figsize=(7, 5))

sns.countplot(
    data=df_copy,
    x="sex",
    hue="survived"
)

plt.title("Survival Count by Gender")
plt.xlabel("Gender")
plt.ylabel("Number of Passengers")
plt.legend(title="Survived")

plt.savefig(
    "images/survival_by_gender.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# ==========================================
# Visualization 5: Passenger Class Distribution
# ==========================================

plt.figure(figsize=(7, 5))

sns.countplot(
    data=df_copy,
    x="pclass"
)

plt.title("Passenger Class Distribution")
plt.xlabel("Passenger Class")
plt.ylabel("Number of Passengers")

plt.savefig(
    "images/passenger_class_distribution.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# ==========================================
# Visualization 6: Correlation Heatmap
# ==========================================

plt.figure(figsize=(10, 7))

correlation = df_copy.corr(numeric_only=True)

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    linewidths=0.5
)

plt.title("Correlation Heatmap")

plt.savefig(
    "images/correlation_heatmap.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# ==========================================
# Project Completed
# ==========================================

print("\n" + "=" * 50)
print("PROJECT COMPLETED SUCCESSFULLY!")
print("=" * 50)
print("All visualizations have been saved in the 'images' folder.")