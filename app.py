import streamlit as st
import pandas as pd
from datetime import datetime, date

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

# --- Calculate blob size based on days remaining ---
def blob_size(row):
    if pd.notna(row["due_date"]):
        days_left = (row["due_date"] - datetime.now()).days
        days_left = max(days_left, 0)  # no negativos
        return 30 + (30 - min(days_left, 30))  # más grande cuanto menos tiempo quede
    else:
        return 30

# --- Display blobs ---
st.subheader("🫧 Your Notes as Cosmic Blobs")

if not df.empty:
    blobs_html = "<div style='display:flex; flex-wrap: wrap; gap: 15px;'>"
    
    for idx, row in df.iterrows():
        size = blob_size(row)
        color = {
            "Urgent 🔴": "red",
            "Ideas 🔵": "blue",
            "Tasks 🟢": "green",
            "Inspiration 🟣": "purple"
        }.get(row["category"], "gray")
        
        # Convert timestamps to string
        created_str = row["created_date"].strftime("%Y-%m-%d %H:%M") if pd.notna(row["created_date"]) else "N/A"
        due_str = row["due_date"].strftime("%Y-%m-%d") if pd.notna(row["due_date"]) else "N/A"
        
        # Tooltip en una sola línea
        tooltip = f"{row['title']} ({row['category']}) | Due: {due_str} | Created: {created_str} | {row['description']}"
        tooltip = tooltip.replace('"', "'")  # evitar comillas dobles
        
        blob_div = f"""
        <div title="{tooltip}" 
             style="
                 width:{size}px;
                 height:{size}px;
                 background-color:{color};
                 border-radius:50%;
                 display:inline-block;
                 cursor:pointer;
             ">
        </div>
        """
        blobs_html += blob_div
    
    blobs_html += "</div>"
    st.markdown(blobs_html, unsafe_allow_html=True)
    
    st.subheader("Table of Notes")
    st.dataframe(df)
else:
    st.info("No notes yet. Add your first note from the sidebar! 🚀")
