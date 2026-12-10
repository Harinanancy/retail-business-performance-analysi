# Retail Business Performance & Profitability Analysis

## Project Overview

The **Retail Business Performance & Profitability Analysis** project focuses on analyzing retail sales data to understand business performance, profitability, customer behavior, and product performance.

The project uses Python, SQL, Power BI, Excel, and Machine Learning techniques to transform raw sales data into meaningful business insights.

## Project Objectives

- Analyze overall retail sales and profit performance.
- Identify top-performing products and categories.
- Understand regional and customer segment performance.
- Examine the impact of discounts on profitability.
- Build an interactive business analytics dashboard.
- Develop a Machine Learning model to predict order profitability.

## Dataset

**Dataset:** Sample Superstore Dataset

- Total Records: 9,994
- Total Columns: 21
- Target Variable for ML: Profit

The dataset includes order details, customer information, product categories, sales, quantity, discounts, and profit.

## Technologies Used

- Python
- Pandas
- NumPy
- SQL
- Power BI
- Excel
- Streamlit
- Plotly
- Scikit-learn
- Matplotlib

## Project Workflow

### 1. Data Cleaning

Used Python and Pandas to:
- Check missing values.
- Identify duplicate records.
- Correct date formats.
- Prepare the dataset for analysis.

### 2. Exploratory Data Analysis (EDA)

Analyzed:
- Sales and profit trends.
- Regional performance.
- Product and category performance.
- Customer segments.
- Discount and profitability relationships.

### 3. Business Intelligence Dashboard

Developed an interactive dashboard to visualize:
- Total Sales
- Total Profit
- Sales Trends
- Regional Performance
- Category and Sub-Category Analysis
- Product Performance

### 4. Machine Learning – Profit Prediction

Developed a Random Forest Regression model to estimate the profit of a retail order.

**Model Features:**
- Sales
- Quantity
- Discount
- Category
- Sub-Category
- Region
- Segment
- Ship Mode
- State
- Order Month
- Order Year

**Target:** Profit

**Model:** Random Forest Regressor

### 5. Model Evaluation

The current model evaluation results are:

| Metric | Random Forest |
|---|---:|
| Mean Absolute Error (MAE) | 27.32 |
| Root Mean Squared Error (RMSE) | 230.39 |
| R² Score | -0.0948 |

The model was also compared with a baseline model.

The Random Forest model achieved a lower MAE than the baseline. However, its negative R² score indicates that further improvement is needed.

These results are experimental and should not be interpreted as guaranteed profit predictions.

## Project Structure

```text
Retail_Business_Analysis/
│
├── 01_Dataset/
│   └── Cleaned_Superstore.csv
│
├── 05_Machine_Learning/
│   ├── profit_prediction.py
│   ├── model_metrics.csv
│   ├── model_comparison.csv
│   ├── feature_importance.csv
│   └── prediction_results.csv
│
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

## How to Run the Project

### Step 1: Clone the Repository

```bash
git clone https://github.com/Harinanancy/retail-business-performance-analysi.git
```

### Step 2: Open the Project Folder

```bash
cd retail-business-performance-analysi
```

### Step 3: Install Required Libraries

```bash
pip install -r requirements.txt
```

### Step 4: Run the Streamlit Dashboard

```bash
streamlit run app.py
```

### Step 5: Run the Machine Learning Model

```bash
python 05_Machine_Learning/profit_prediction.py
```

## Future Improvements

- Improve Machine Learning model performance.
- Experiment with Gradient Boosting and other regression algorithms.
- Investigate extreme profit and loss values.
- Perform further feature engineering.
- Improve prediction accuracy using appropriate evaluation methods.

## Conclusion

This project combines data analytics, business intelligence, and Machine Learning to understand retail business performance and profitability.

It demonstrates practical skills in data cleaning, exploratory data analysis, dashboard development, model building, and model evaluation.