from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "customer_churn.csv"
OUTPUT_DIR = BASE_DIR / "outputs"


def save_bar_chart(data, title, ylabel, filename, color="#EB5757"):
    ax = data.plot(kind="bar", figsize=(8, 4), color=color)
    ax.set_title(title)
    ax.set_ylabel(ylabel)
    ax.set_xlabel("")
    plt.xticks(rotation=30, ha="right")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / filename)
    plt.close()


def main():
    OUTPUT_DIR.mkdir(exist_ok=True)

    df = pd.read_csv(DATA_PATH)
    df["is_churned"] = df["churn"].eq("Yes")
    df["tenure_group"] = pd.cut(
        df["tenure_months"],
        bins=[0, 6, 12, 24, 60],
        labels=["0-6 months", "7-12 months", "13-24 months", "24+ months"],
        include_lowest=True,
    )

    churn_rate = df["is_churned"].mean()
    avg_charges = df.groupby("churn")["monthly_charges"].mean().sort_values(ascending=False)
    churn_by_contract = df.groupby("contract_type")["is_churned"].mean().sort_values(ascending=False)
    churn_by_payment = df.groupby("payment_method")["is_churned"].mean().sort_values(ascending=False)
    churn_by_tenure = df.groupby("tenure_group", observed=True)["is_churned"].mean()

    print("Customer Churn Summary")
    print(f"Total Customers: {len(df)}")
    print(f"Churn Rate: {churn_rate:.2%}")
    print()

    print("Average Monthly Charges by Churn Status")
    print(avg_charges)
    print()

    print("Churn Rate by Contract Type")
    print(churn_by_contract.apply(lambda value: f"{value:.2%}"))
    print()

    print("Churn Rate by Payment Method")
    print(churn_by_payment.apply(lambda value: f"{value:.2%}"))
    print()

    print("Recommended Actions")
    print("- Prioritize early-tenure customers for onboarding and support.")
    print("- Offer annual-plan incentives to month-to-month customers.")
    print("- Monitor high monthly charges and frequent support tickets as churn signals.")

    save_bar_chart(churn_by_contract, "Churn Rate by Contract Type", "Churn Rate", "churn_by_contract.png")
    save_bar_chart(churn_by_payment, "Churn Rate by Payment Method", "Churn Rate", "churn_by_payment.png")
    save_bar_chart(churn_by_tenure, "Churn Rate by Tenure Group", "Churn Rate", "churn_by_tenure.png", "#F2994A")


if __name__ == "__main__":
    main()

