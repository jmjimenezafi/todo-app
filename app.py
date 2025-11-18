import streamlit as st
import pandas as pd
from datetime import datetime, date
import altair as alt
import numpy as np

# --- File to store data ---
DATA_FILE = "data.csv"

# --- Load existing data ---
try:
    df = pd.read_csv(DATA_FILE, parse_dates=["created_date", "due_date"])
except FileNotFoundError:
    df = pd.DataFrame(columns=["category", "title", "description", "created_date", "due_date"])

st.title("🌌 Cosmic Blobs Notebook 🫧")

# --- Sidebar: Add new note ---
st.sidebar.header("Add a New Note")
category = st.sidebar.selectbox("Category", ["Urgent 🔴", "Ideas 🔵", "Tasks 🟢", "Inspiration 🟣"])
title = st.sidebar.text_input("Title")
description = st.sidebar.text_area("Description")
due_date_input = st.sidebar.date_input("Due Date (optional)", value=None)

if st.sidebar.button("Add Note 🚀"):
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
    st.success("Note added!")

# --- Convert dates ---
df["created_date"] = pd.to_datetime(df["created_date"], errors="coerce")
df["due_date"] = pd.to_datetime(df["due_date"], errors="coerce")

# --- Function to calculate blob size based on time remaining ---
def blob_size(row):
    if pd.notna(row["due_date"]):
        days_left = (row["due_date"] - datetime.now()).days
        return max(10, days_left * 3)  # scaling factor
    else:
        return 10  # default size

# --- Prepare blobs ---
if not df.empty:
    viz_df = df.copy()
    viz_df["blob_size"] = viz_df.apply(blob_size, axis=1)

    # Random positions for the blobs to cluster together
    np.random.seed(42)
    viz_df["x"] = np.random.normal(loc=0, scale=1, size=len(viz_df))
    viz_df["y"] = np.random.normal(loc=0, scale=1, size=len(viz_df))

    # Plot
    chart = alt.Chart(viz_df).mark_circle(opacity=0.7).encode(
        x="x",
        y="y",
        size=alt.Size("blob_size:Q", legend=None),
        color=alt.Color("category:N", legend=None),
        tooltip=["title", "description", "category", "created_date", "due_date"]
    ).properties(
        width=700,
        height=500,
        title="🫧 Your Notes as Cosmic Blobs"
    )

    st.altair_chart(chart, use_container_width=True)

    st.subheader("Table of Notes")
    st.dataframe(df)
else:
    st.info("No notes yet. Add your first note from the sidebar! 🚀")
