# Customer Churn Analysis

An analyst portfolio project focused on customer behavior analysis, churn risk identification, and retention recommendations.

## Objective

Analyze customer data to identify churn patterns and understand which factors are most associated with customer loss. The project demonstrates data cleaning, exploratory data analysis, visualization, and insight generation for business decision-making.

## Business Questions

- What is the overall customer churn rate?
- Which contract types have the highest churn?
- Does monthly spend influence churn risk?
- Are low-tenure customers more likely to leave?
- What retention actions can reduce churn?

## Tools Used

- Python
- SQL
- Pandas
- Matplotlib
- Excel

## Dataset

The sample dataset contains customer-level records with:

- Customer ID
- Tenure
- Contract type
- Monthly charges
- Support tickets
- Payment method
- Churn status

## Key Metrics

- Churn rate
- Average monthly charges by churn status
- Churn by contract type
- Churn by payment method
- Churn by tenure group

## Project Structure

```text
customer-churn-analysis/
├── data/
│   └── customer_churn.csv
├── outputs/
│   └── .gitkeep
├── churn_analysis.py
├── requirements.txt
└── README.md
```

## How to Run

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the analysis:

```bash
python churn_analysis.py
```

The script prints churn insights and creates charts in the `outputs` folder.

## Insights Covered

- Churn rate calculation
- Churn distribution by customer contract
- Monthly charge comparison for retained and churned customers
- Tenure-based churn risk
- Retention-focused business recommendations

