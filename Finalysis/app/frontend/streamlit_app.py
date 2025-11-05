import streamlit as st
import requests
import pandas as pd
import matplotlib.pyplot as plt
import io

st.set_page_config(page_title="Finalysis Dashboard", layout="wide")

st.title("💰 Finalysis - Smart Bank Statement Analyzer")
st.markdown("Upload your bank statement PDF and get instant insights into your finances. \
All processing is done **locally and securely** 🔒")

uploaded_file = st.file_uploader("📄 Upload Bank Statement (PDF)", type=["pdf"])

if uploaded_file:
    with st.spinner("Processing your statement... ⏳"):
        try:
            # Send file to FastAPI backend
            files = {"file": (uploaded_file.name, uploaded_file, "application/pdf")}
            response = requests.post("http://127.0.0.1:8000/statement/upload", files=files)
            
            if response.status_code != 200:
                st.error(f"❌ Error: {response.json().get('detail', 'Unknown error')}")
            else:
                data = response.json()
                st.success("✅ Analysis complete!")

                summary = data["summary"]
                st.subheader("📊 Summary")
                st.write(pd.DataFrame([summary]))

                # Category chart
                top_categories = pd.DataFrame(data["top_categories"])
                if not top_categories.empty:
                    st.subheader("💸 Top Spending Categories")
                    fig, ax = plt.subplots()
                    ax.bar(top_categories["category"], top_categories["withdrawal_amt"])
                    ax.set_xlabel("Category")
                    ax.set_ylabel("Amount (₹)")
                    ax.set_title("Top Expense Categories")
                    st.pyplot(fig)
                else:
                    st.info("No expense categories detected.")

                # Monthly trend chart
                monthly_trends = pd.DataFrame(data["monthly_trends"])
                if not monthly_trends.empty:
                    st.subheader("📅 Monthly Trends")
                    fig2, ax2 = plt.subplots()
                    ax2.plot(monthly_trends["month"], monthly_trends["withdrawal_amt"], label="Withdrawals")
                    ax2.plot(monthly_trends["month"], monthly_trends["deposit_amt"], label="Deposits")
                    ax2.set_xlabel("Month")
                    ax2.set_ylabel("Amount (₹)")
                    ax2.legend()
                    ax2.set_title("Monthly Deposit vs Withdrawal Trend")
                    st.pyplot(fig2)
                else:
                    st.info("No monthly trend data available.")

        except Exception as e:
            st.error(f"Unexpected error: {e}")
