import streamlit as st
import pandas as pd
import os
from datetime import datetime
import matplotlib.pyplot as plt
import streamlit as st

import streamlit as st

# ------------------ SESSION ------------------
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

# ------------------ LOGIN ------------------
st.title("🔐 Login System")

if not st.session_state.logged_in:

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        if username == "tanisha" and password == "1234":
            st.session_state.logged_in = True
            st.rerun()
        else:
            st.error("Invalid credentials")

# ------------------ APP ------------------
else:
    st.success("Welcome 🎉")

    if st.button("Logout"):
        st.session_state.logged_in = False
        st.rerun()

# ---------- CONFIG ----------
    st.set_page_config(page_title="Expense Tracker", layout="wide")

    FILE = "expenses.csv"

# ---------- LOAD DATA ----------
    if os.path.exists(FILE):
        df = pd.read_csv(FILE)
    else:
        df = pd.DataFrame(columns=["date", "category", "amount", "description"])

# ---------- SIDEBAR ----------
    st.sidebar.title("💸 Navigation")
    menu = st.sidebar.radio("Go to", ["Add Expense", "Dashboard", "Reports"])

# ---------- ADD EXPENSE ----------
    if menu == "Add Expense":
        st.title("➕ Add Expense")

        col1, col2 = st.columns(2)

        with col1:
            date = st.date_input("Date", datetime.today())
            category = st.selectbox("Category", ["Food", "Travel", "Shopping", "Bills", "Other"])

        with col2:
            amount = st.number_input("Amount", min_value=0.0)
            description = st.text_input("Description")

        if st.button("Add Expense"):
            new_data = pd.DataFrame({
                "date": [date],
                "category": [category],
                "amount": [amount],
                "description": [description]
            })

            df = pd.concat([df, new_data], ignore_index=True)
            df.to_csv(FILE, index=False)

            st.success("✅ Expense Added!")

# ---------- DASHBOARD ----------
    elif menu == "Dashboard":
        st.title("📊 Expense Dashboard")
        if not df.empty:
    # Step 1
            df["date"] = pd.to_datetime(df["date"])
            df["month"] = df["date"].dt.to_period("M")

    # Step 2
            selected_month = st.selectbox('Select Month',sorted(df['month'].unique()))
            filtered_df=df[df['month']==selected_month]
            st.write(filtered_df)
            total = filtered_df["amount"].sum()
            st.metric("💰 Total Spending", total)
            max=filtered_df['amount'].max()
            st.metric('Maximum Spending',max)
            min=filtered_df['amount'].min()
            st.metric('Minimum Spending',min)
    #filter by category
            selected_category=st.selectbox('Choose category',df['category'].unique())
            filtered_df=df[df["category"]==selected_category]
        
            total = filtered_df["amount"].sum()
            st.metric("💰 Total Spending", total)
            max=filtered_df['amount'].max()
            st.metric('Maximum Spending',max)
            min=filtered_df['amount'].min()
            st.metric('Minimum Spending',min)
    # Step 4
        
    # Chart
        # Ensure datetime
            df["date"] = pd.to_datetime(df["date"])
            start_date=st.date_input('start date')
            end_date=st.date_input('end date')
# Apply filter
        filtered_df = df[
            (df["date"] >= pd.to_datetime(start_date)) &
            (df["date"] <= pd.to_datetime(end_date))
        ]

# Remove nulls
        filtered_df = filtered_df.dropna(subset=["category", "amount"])

# Bar chart
        cat_data = filtered_df.groupby("category")["amount"].sum()
        st.bar_chart(cat_data)

# Pie chart
        st.subheader("🥧 Expense Distribution")
        if not cat_data.empty:
            fig, ax = plt.subplots(figsize=(3,3))
            ax.pie(cat_data, labels=cat_data.index, autopct='%1.1f%%')
            st.pyplot(fig)
        else:
            st.warning("No data available")

# Line chart
        st.subheader("📈 Spending Over Time")
        daily = filtered_df.groupby("date")["amount"].sum().reset_index()
        daily = daily.sort_values("date")
        st.line_chart(daily.set_index("date"))



# ---------- REPORTS ----------
    elif menu == "Reports":
        st.title("📁 Reports")

        if not df.empty:
            df["date"] = pd.to_datetime(df["date"])

        # Filter
            st.subheader("🔍 Filter Data")

            category = st.selectbox("Category", ["All"] + list(df["category"].unique()))

            if category != "All":
                df = df[df["category"] == category]

            st.dataframe(df)

        # Download
            st.subheader("📥 Download Data")
            csv = df.to_csv(index=False).encode('utf-8')

            st.download_button(
                label="Download CSV",
                data=csv,
                file_name='expenses_report.csv',
                mime='text/csv'
            )

        else:
            st.warning("No data to show")