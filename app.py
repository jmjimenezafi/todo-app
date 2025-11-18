import streamlit as st
import pandas as pd
from datetime import datetime, date
import altair as alt

# --- File to store data ---
DATA_FILE = "data.csv"

# --- Load existing data ---
try:
    df = pd.read_csv(DATA_FILE, parse_dates=["created_date", "due_date"])
except FileNotFoundError:
    df = pd.DataFrame(columns=["category", "title", "description", "created_date", "due_date"])

st.title("🌌 Cosmic Notebook 🪐")

# --- Sidebar: Add new note ---
st.sidebar.header("Add a New Cosmic Note")
category = st.sidebar.selectbox("Category", ["Urgent 🔴", "Ideas 🔵", "Tasks 🟢", "Inspiration 🟣"])
title = st.sidebar.text_input("Title")
description = st.sidebar.text_area("Description")
due_date_input = st.sidebar.date_input("Due Date (optional)", value=None)

if st.sidebar.button("Launch Note into the Universe 🚀"):
    created_date = datetime.now()
    due_date_val = due_date_input if isinstance(due_date_input, date) else None
    new_row = {
        "category": category,
        "title": title,
        "description": description,
        "created_date": created_date,
        "due_date": due_date_val
    }
    df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
    df.to_csv(DATA_FILE, index=False)   
    st.balloons()
    st.success("🌟 Note launched into the universe!")

# --- Convert dates before using them ---
df["created_date"] = pd.to_datetime(df["created_date"], errors="coerce")
df["due_date"] = pd.to_datetime(df["due_date"], errors="coerce")

# --- Function to calculate planet size based on due date ---
def size_from_due(row):
    if pd.notna(row["due_date"]):
        delta = (row["due_date"] - datetime.now()).days
        return max(5, 50 - delta)  # bigger = more urgent
    else:
        return 10  # default size if no due date

# --- Prepare data for visualization ---
if not df.empty:
    viz_df = df.copy()

    # Map categories to numbers
    category_map = {cat: i for i, cat in enumerate(viz_df["category"].unique())}
    viz_df["category_num"] = viz_df["category"].map(category_map)

    # Distance from "sun"
    viz_df["days_since_created"] = (datetime.now() - viz_df["created_date"]).dt.days
    viz_df["distance"] = viz_df["days_since_created"] + 1

    # Planet size
    viz_df["planet_size"] = viz_df.apply(size_from_due, axis=1)
    
    # Altair scatter plot (universe)
    chart = alt.Chart(viz_df).mark_circle().encode(
        x=alt.X("category_num:Q", title="Category"),
        y=alt.Y("distance:Q", title="Distance from Sun (days since creation)"),
        size=alt.Size("planet_size:Q", legend=None),
        color=alt.Color("category:N", legend=None),
        tooltip=["title", "description", "category", "created_date", "due_date"]
    ).properties(
        width=700,
        height=500,
        title="🌠 Your Cosmic Notes Universe"
    )
    
    st.altair_chart(chart, use_container_width=True)
    
    # Optional: show raw table
    st.subheader("Table of Notes")
    st.dataframe(df)
else:
    st.info("No notes yet. Launch your first cosmic note from the sidebar! 🚀")
