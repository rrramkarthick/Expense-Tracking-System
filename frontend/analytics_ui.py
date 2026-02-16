import streamlit as st
from datetime import datetime
import requests
import pandas as pd

API_URL = "http://localhost:8000"

def get_analytics_by_category():
    col1, col2 = st.columns(2)
    with col1:
        start_date = st.date_input("Start Date", datetime(2024,8,1))
    with col2:
        end_date = st.date_input("End Date", datetime(2024,8,5))

    if st.button("Get Analytics"):
        payload = {
            "start_date" : start_date.strftime("%Y-%m-%d"),
            "end_date" : end_date.strftime("%Y-%m-%d")
        }

        response = requests.post(f"{API_URL}/analytics", json=payload)
        if response.status_code == 200:
            result = response.json()

            data = {
                "Category" : list(result.keys()),
                "Total" : [result[category]['total'] for category in result],
                "Percentage" : [result[category]['percentage'] for category in result]
            }
            df = pd.DataFrame(data)
            df.sort_values(by=["Percentage"], ascending=False, inplace=True)
            df.set_index("Category", inplace=True)

            st.title("Expense Breakdown by category")

            st.bar_chart(data=df['Percentage'], use_container_width=True)

            st.table(df)

        else:
            st.error(f"Error: {response.status_code}")

def get_analytics_by_month():
    st.title("Expense Breakdown by month")
    response = requests.get(f"{API_URL}/analytics_monthly")
    if response.status_code == 200:
        result = response.json()
        data = {
            "Month" : [row['month'] for row in result],
            "Total" : [row['total'] for row in result]
        }
        df = pd.DataFrame(data)
        df.sort_values(by=["Month"], ascending=True, inplace=True)
        df.set_index("Month", inplace=True)

        st.bar_chart(data=df['Total'], use_container_width=True)

        st.table(df)