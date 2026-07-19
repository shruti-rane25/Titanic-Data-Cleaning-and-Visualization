# Titanic Data Cleaning and Visualization

## Project Overview

This project performs data cleaning and exploratory data analysis (EDA) on the Titanic dataset using Python.

The project includes:
- Data cleaning
- Handling missing values
- Exploratory Data Analysis (EDA)
- Data visualization using Matplotlib and Seaborn

---

##  Project Structure

```
Data-Cleaning-and-Visualization/
│
├── dataset/
│   └── titanic_data.csv
│
├── images/
│   ├── age_histogram.png
│   ├── age_boxplot.png
│   ├── survival_count.png
│   ├── survival_by_gender.png
│   ├── passenger_class_distribution.png
│   └── correlation_heatmap.png
│
├── src/
│   └── main.py
│
├── README.md
├── requirements.txt
└── .gitignore
```

---

##  Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn

---

##  Visualizations

- Age Distribution Histogram
- Age Box Plot
- Survival Count
- Survival by Gender
- Passenger Class Distribution
- Correlation Heatmap

---

##  Data Cleaning Steps

- Removed the `deck` column because of excessive missing values.
- Filled missing values in the `age` column using the median.
- Filled missing values in the `embarked` column using the mode.

---

##  How to Run

```bash
pip install -r requirements.txt
```

```bash
python src/main.py
```

---

##  Dataset

Titanic Dataset

---

##  Author

Shruti Rane