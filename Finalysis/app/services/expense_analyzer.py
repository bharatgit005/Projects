import pandas as pd
from datetime import datetime

def generate_insights(df: pd.DataFrame) -> dict:
    """
    Analyzes sanitized bank transaction data and returns
    summary stats, top spending categories, and monthly trends.
    """

    try:
        # 🧩 Ensure expected columns exist
        expected_cols = ["date", "narration", "withdrawal_amt", "deposit_amt", "closing_balance"]
        for col in expected_cols:
            if col not in df.columns:
                df[col] = 0.0 if "amt" in col or "balance" in col else ""

        # 🧩 Clean & normalize date column
        df["date"] = pd.to_datetime(df["date"], errors="coerce")
        df.dropna(subset=["date"], inplace=True)

        # 🧩 Calculate summary metrics
        total_withdrawal = df["withdrawal_amt"].sum()
        total_deposit = df["deposit_amt"].sum()
        avg_balance = df["closing_balance"].replace(0, pd.NA).mean(skipna=True)
        latest_balance = df["closing_balance"].replace(0, pd.NA).dropna().iloc[-1] if not df["closing_balance"].dropna().empty else 0.0

        summary = {
            "total_withdrawals": round(total_withdrawal, 2),
            "total_deposits": round(total_deposit, 2),
            "average_balance": round(avg_balance, 2) if pd.notna(avg_balance) else 0.0,
            "latest_balance": round(latest_balance, 2),
            "transaction_count": len(df)
        }

        # 🧩 Identify top spending categories (based on narration keywords)
        def categorize(narration: str) -> str:
            narration = str(narration).lower()
            if any(x in narration for x in ["atm", "cash"]):
                return "Cash Withdrawal"
            if any(x in narration for x in ["upi", "gpay", "phonepe", "paytm"]):
                return "UPI / Digital Payment"
            if any(x in narration for x in ["bill", "electric", "gas", "water", "recharge"]):
                return "Bills & Utilities"
            if any(x in narration for x in ["salary", "credit", "neft", "imps"]):
                return "Income / Transfer"
            if any(x in narration for x in ["emi", "loan"]):
                return "Loan / EMI"
            if any(x in narration for x in ["shop", "amazon", "flipkart", "store", "mall"]):
                return "Shopping"
            return "Others"

        df["category"] = df["narration"].apply(categorize)

        # 🧩 Group & summarize spending by category
        category_summary = (
            df.groupby("category")["withdrawal_amt"]
            .sum()
            .sort_values(ascending=False)
            .reset_index()
            .to_dict(orient="records")
        )

        # 🧩 Monthly trend analysis
        df["month"] = df["date"].dt.to_period("M").astype(str)
        monthly_summary = (
            df.groupby("month")[["withdrawal_amt", "deposit_amt"]]
            .sum()
            .reset_index()
            .to_dict(orient="records")
        )

        insights = {
            "summary": summary,
            "top_categories": category_summary,
            "monthly_trends": monthly_summary
        }

        return insights

    except Exception as e:
        raise Exception(f"Error generating insights: {e}")
