import streamlit as st
from firebase_config import db
from datetime import date

# App title
st.title("💰 Cloud Budget Planner")

st.write("Track your income and expenses easily.")

# Expense input form
st.subheader("Add New Expense")

category = st.selectbox(
    "Expense Category",
    ["Food", "Transport", "Bills", "Shopping", "Entertainment", "Other"]
)

amount = st.number_input(
    "Amount (Ksh)",
    min_value=0
)

description = st.text_input(
    "Description"
)

expense_date = st.date_input(
    "Date",
    date.today()
)

# Save expense
if st.button("Add Expense"):
    expense = {
        "category": category,
        "amount": amount,
        "description": description,
        "date": str(expense_date)
    }

    db.collection("expenses").add(expense)

    st.success("Expense added successfully! 🎉")
    # Display expenses
st.subheader("📋 Your Expenses")

expenses = db.collection("expenses").stream()

expense_list = []

for expense in expenses:
    data = expense.to_dict()
    expense_list.append(data)

if expense_list:
    st.table(expense_list)
else:
    st.info("No expenses added yet.")
    # Calculate total spending

st.subheader("💵 Spending Summary")

total_spent = 0

for expense in expense_list:
    total_spent += expense["amount"]

st.metric(
    label="Total Expenses",
    value=f"Ksh {total_spent}"
)
# Add Income
st.subheader("💰 Add Income")

income_source = st.selectbox(
    "Income Source",
    ["Salary", "Business", "Freelance", "Gift", "Other"]
)

income_amount = st.number_input(
    "Income Amount (Ksh)",
    min_value=0
)

income_date = st.date_input(
    "Income Date",
    date.today()
)

if st.button("Add Income"):
    income = {
        "source": income_source,
        "amount": income_amount,
        "date": str(income_date)
    }

    db.collection("income").add(income)

    st.success("Income added successfully! 🎉")
    # Balance Summary

st.subheader("🏦 Account Summary")

# Get income data
income_records = db.collection("income").stream()

total_income = 0

for income in income_records:
    data = income.to_dict()
    total_income += data["amount"]


# Calculate balance

balance = total_income - total_spent


st.metric(
    label="Total Income",
    value=f"Ksh {total_income}"
)

st.metric(
    label="Current Balance",
    value=f"Ksh {balance}"
)