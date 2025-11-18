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

# --- Calculate blob size ---
def blob_size(row):
    if pd.notna(row["due_date"]):
        days_left = (row["due_date"] - datetime.now()).days
        days_left = max(days_left, 0)
        return 80 + (50 - min(days_left, 50))  # más grande cuanto menos días
    else:
        return 60

# --- Display blobs ---
st.subheader("🫧 Your Notes as Cosmic Blobs")

if not df.empty:
    colors = {
        "Urgent 🔴": "#ff4d4d",
        "Ideas 🔵": "#4da6ff",
        "Tasks 🟢": "#33cc33",
        "Inspiration 🟣": "#b366ff"
    }

    placeholder = st.empty()  # para mostrar detalles del blob seleccionado

    # Crear filas de 4 columnas para mostrar blobs
    num_cols = 4
    for i in range(0, len(df), num_cols):
        cols = st.columns(num_cols)
        for j, col in enumerate(cols):
            if i + j >= len(df):
                break
            row = df.iloc[i + j]
            size = blob_size(row)
            color = colors.get(row["category"], "gray")
            
            # Mostrar blob como botón grande con título
            if col.button(row['title'], key=f"blob_{i+j}"):
                created_str = row["created_date"].strftime("%Y-%m-%d %H:%M") if pd.notna(row["created_date"]) else "N/A"
                due_str = row["due_date"].strftime("%Y-%m-%d") if pd.notna(row["due_date"]) else "N/A"
                # Mostrar detalles en placeholder
                with placeholder.expander(f"Details for {row['title']}"):
                    st.write(f"**Category:** {row['category']}")
                    st.write(f"**Created:** {created_str}")
                    st.write(f"**Due Date:** {due_str}")
                    st.write(f"**Description:** {row['description']}")
            
            # Renderizar blob circular grande con título centrado
            col.markdown(
                f"""
                <div style="
                    width:{size}px;
                    height:{size}px;
                    background-color:{color};
                    border-radius:50%;
                    display:flex;
                    align-items:center;
                    justify-content:center;
                    font-weight:bold;
                    color:white;
                    font-size:14px;
                    margin:auto;
                ">
                    {row['title']}
                </div>
                """,
                unsafe_allow_html=True
            )
else:
    st.info("No notes yet. Add your first note from the sidebar! 🚀")
