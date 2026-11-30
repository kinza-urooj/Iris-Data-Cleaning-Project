# 🌸 Iris Data Cleaning Project

## About
This project focuses on cleaning and preparing the Iris Flower Dataset using Python and Pandas. The goal is to improve data quality and prepare the dataset for Exploratory Data Analysis (EDA) and Machine Learning.

## 🛠️ Technologies Used
- Python
- Pandas
- CSV
- JSON

## 🧹 Data Cleaning Steps
- Loaded the dataset using Pandas
- Inspected dataset shape, columns, and data types
- Checked and handled missing values
- Removed duplicate records
- Removed the unnecessary ID column
- Cleaned column names
- Converted measurement columns to numeric data types
- Standardized species names
- Detected outliers using the IQR method
- Validated the cleaned dataset
- Exported cleaned data to CSV and JSON formats

## 📁 Project Files
| File | Description |
|---|---|
| `cleaning.py` | Python data cleaning script |
| `iris.csv` | Original dataset |
| `iris_cleaned.csv` | Cleaned dataset in CSV format |
| `iris_cleaned.json` | Cleaned dataset in JSON format |

## ▶️ How to Run

1. Clone or download this repository.
2. Install Pandas:

   `python -m pip install pandas`

3. Run the cleaning script:

   `python cleaning.py`

## 🎯 Learning Objectives
- Data preprocessing
- Missing value handling
- Duplicate removal
- Data type conversion
- Outlier detection
- File handling and data export

## Dataset
Iris Flower Dataset from Kaggle:  
https://www.kaggle.com/datasets/uciml/iris

## Status
Completed — Data cleaning and exporting to CSV and JSON.
