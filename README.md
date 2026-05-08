# Telco Customer Churn Analysis & Insights Dashboard

![Project Banner](Screenshot%202026-05-08%20165047.png)

## 📌 Project Overview
This project provides a comprehensive analysis of customer attrition (churn) for a Telecommunications company. The goal was to identify the key factors driving customers to leave and provide data-backed strategic recommendations to improve retention rates.

The project follows a complete Data Analytics lifecycle: **Data Extraction -> Cleaning (Python) -> Transformation -> Visualization (Power BI) -> Insight Generation.**

## 🛠️ Tech Stack & Tools
* **Language:** Python 3.13
* **Libraries:** Pandas, NumPy
* **Data Visualization:** Microsoft Power BI
* **Environment:** VS Code / Jupyter Notebook

## 📂 Project Structure & Workflow
1.  **Raw Data:** `Customer Churn Analysis & Insights Dashboard.csv` (The initial dataset with 7,043 records).
2.  **Data Cleaning (`Customer_Churn_Analysis.py`):**
    * Handled missing values in `TotalCharges` by converting the column from String to Numeric (Float).
    * Removed null records and duplicates to ensure data integrity.
    * Standardized the `SeniorCitizen` column (from 0/1 to No/Yes) for better visual representation.
3.  **Processed Data:** `Cleaned_Telco_Churn.csv` (The final cleaned dataset used for BI).
4.  **Dashboard:** `Telco_Customer_Churn_Analysis_And_Insights_Dashboard.pbix` (Interactive Power BI report).

## 🔍 Key Insights from Dashboard
* **Churn Rate (26.58%):** A significant portion of the customer base is leaving, primarily driven by Month-to-Month contracts.
* **Contract Risk:** Customers on short-term contracts are 5x more likely to churn than those on 1 or 2-year plans.
* **Service Impact:** Fiber Optic users show higher attrition, indicating potential issues with pricing or service quality compared to DSL.
* **Payment Behavior:** Electronic Check users exhibit the highest churn frequency, suggesting a need to promote automated payment methods.

## 🚀 Strategic Recommendations
* **Incentivize Long-term Contracts:** Offer discounts or loyalty rewards to transition Month-to-Month users to yearly plans.
* **Service Audit:** Conduct a deep dive into Fiber Optic service performance and technical support.
* **Payment Migration:** Provide small billing credits for customers switching to Auto-pay or Credit Card payments.

## 👤 Author
**Payal Saxena**
* **GitHub:** [Payal966-coder](https://github.com/Payal966-coder)
* **LinkedIn:** [Payal Saxena Profile](https://www.linkedin.com/in/payal-saxena-91332b289/)

---
*If you find this project useful, feel free to ⭐ the repository!*
