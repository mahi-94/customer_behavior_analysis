# Customer Shopping Behavior Analysis

An end-to-end data analytics project that analyzes customer shopping behavior using Python, SQL, and Power BI — covering the full workflow from raw data to a business-ready dashboard and report.

## Overview

This project analyzes a customer shopping dataset of **3,900 transactions** to uncover insights into spending patterns, customer segments, product preferences, and subscription behavior. The goal is to demonstrate a complete data analytics pipeline: from data cleaning and exploration in Python, to structured querying in SQL, to interactive visualization in Power BI, and finally, clear reporting for business stakeholders.

## Dataset

- **Source:** Customer shopping behavior dataset
- **Size:** 3,900 records
- **Fields include:** Customer demographics, purchase amount, product category, subscription status, shipping type, review ratings, and more

## Tools & Technologies

| Tool | Purpose |
|------|---------|
| **Python** (Pandas, NumPy) | Data loading, cleaning, and exploratory data analysis (EDA) |
| **SQL** (PostgreSQL / MySQL / SQL Server) | Querying data to answer business questions |
| **Power BI** | Building an interactive dashboard for data visualization |
| **Gamma** | Creating a presentation (PPT) to communicate findings |
| **Microsoft Word** | Final written project report |

## Project Steps

1. **Load Dataset**
   Imported the raw dataset into Python using Pandas for initial inspection.

2. **Exploratory Data Analysis (EDA)**
   Explored data distributions, identified trends, and checked for missing values, outliers, and inconsistencies.

3. **Data Cleaning**
   Handled missing values, standardized column formats, removed duplicates, and engineered new features for deeper analysis.

4. **SQL Analysis**
   Loaded the cleaned dataset into a SQL database (PostgreSQL / MySQL / SQL Server) and wrote queries to answer key business questions related to revenue, customer segments, and product performance.

5. **Dashboard Development**
   Built an interactive Power BI dashboard to visualize customer behavior, revenue trends, and category-wise performance.

6. **Reporting**
   Documented the full analysis, methodology, and findings in a written report.

7. **Presentation**
   Created a summary presentation using Gamma to communicate insights in a clear, visual format for stakeholders.

## Dashboard Features

- Dynamic filters: Subscription Status, Gender, Category, Shipping Type
- Revenue and Sales breakdown by Product Category
- Revenue and Sales breakdown by Age Group
- Subscription status distribution (donut chart)
- Key KPIs: Number of Customers, Average Purchase Amount, Average Review Rating

## Key Insights

- Average purchase amount: **$59.76**
- Average customer review rating: **3.75**
- Only **27%** of customers are active subscribers, highlighting a retention opportunity
- **Clothing** is the top-performing category in both revenue and sales
- **Adult** customers contribute the highest revenue and sales, followed by Middle Age, Senior, and Young segments

## Project Files

| File | Description |
|------|--------------|
| `customer_shopping_behavior.csv` | Raw dataset |
| `notebooks_Intro.ipynb` | Python notebook for data cleaning and EDA |
| `python.py` | Data preprocessing script |
| `SQL-Questions.sql` | SQL queries for business question analysis |
| `Power BI Dashboard.pbix` | Interactive Power BI dashboard |
| `Customer Behavior Report.docx` | Full written project report |

## How to Run

1. **Clone the repository**
   ```
   git clone https://github.com/mahi-94/customer_behavior_analysis.git
   cd customer_behavior_analysis
   ```

2. **Set up Python environment**
   ```
   pip install pandas numpy matplotlib seaborn
   ```

3. **Run the notebook**
   Open `notebooks_Intro.ipynb` in Jupyter Notebook or JupyterLab to view the data cleaning and EDA process.

4. **Run SQL queries**
   Import `customer_shopping_behavior.csv` into your preferred SQL database (PostgreSQL / MySQL / SQL Server) and run the queries in `SQL-Questions.sql`.

5. **View the dashboard**
   Open `Power BI Dashboard.pbix` in Power BI Desktop to explore the interactive dashboard.

6. **Read the report**
   Open `Customer Behavior Report.docx` for the full write-up of findings and recommendations.

## Objective

This project demonstrates practical, end-to-end data analytics skills — data cleaning, SQL querying, dashboard design, and business reporting — aimed at turning raw transactional data into actionable insights for decision-making.

## Contact

Feel free to connect or reach out with feedback and questions.# customer_behavior_analysis
End-to-end data analytics project analyzing 3,900 customer transactions using Python, PostgreSQL, and Power BI. Covers data cleaning, feature engineering, database integration, and an interactive dashboard revealing spending patterns, customer segments, product preferences, and subscription behavior.
