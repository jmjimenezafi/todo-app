import streamlit as st
import pandas as pd
from datetime import datetime

# --- File to store data ---
DATA_FILE = "data.csv"

# --- Load existing data ---
try:
    df = pd.read_csv(DATA_FILE)
except FileNotFoundError:
    df = pd.DataFrame(columns=["category", "title", "description", "created_date", "due_date"])

st.title("Universal Notes App 🗃️")

# --- Sidebar: Add new entry ---
st.sidebar.header("Add New Entry")
category = st.sidebar.text_input("Category")
title = st.sidebar.text_input("Title")
description = st.sidebar.text_area("Description")
due_date = st.sidebar.date_input("Due Date (optional)")

if st.sidebar.button("Save"):
    created_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    due_date_str = due_date.strftime("%Y-%m-%d") if due_date else ""
    new_row = {
        "category": category,
        "title": title,
        "description": description,
        "created_date": created_date,
        "due_date": due_date_str
    }
    df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
    df.to_csv(DATA_FILE, index=False)
    st.success("Entry saved ✅")

# --- Main table ---
st.header("Saved Entries")
filter_cat = st.text_input("Filter by category (optional)")
if filter_cat:
    display_df = df[df["category"].str.contains(filter_cat, case=False)]
else:
    display_df = df

st.dataframe(display_df)
