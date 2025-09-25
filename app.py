# app.py

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from collections import Counter
import re

# -------------------------------
# 1. Load cleaned data
# -------------------------------
st.title("CORD-19 Data Explorer")
st.write("Simple exploration of COVID-19 research paper using the metadata file.")

@st.cache_data
def load_data():
    return pd.read_csv("metadata_clean.csv")

df = load_data()

# -------------------------------
# 2. Interactive filters
# -------------------------------
min_year = int(df["year"].min())
max_year = int(df["year"].max())

year_range = st.slider(
    "Select publication year range:",
    min_year, max_year, (2020, 2021)
)

filtered_df = df[(df["year"] >= year_range[0]) & (df["year"] <= year_range[1])]

st.write(f"Showing {len(filtered_df)} papers published between {year_range[0]} and {year_range[1]}")

# -------------------------------
# 3. Visualizations
# -------------------------------
# Publications by year
st.subheader("📊 Publications by Year")
year_counts = filtered_df["year"].value_counts().sort_index()
fig, ax = plt.subplots()
ax.bar(year_counts.index, year_counts.values)
ax.set_xlabel("Year")
ax.set_ylabel("Number of Papers")
st.pyplot(fig)

# Top 10 journals
st.subheader("🏛 Top 10 Journals")
top_journals = filtered_df["journal"].value_counts().head(10)
fig, ax = plt.subplots()
top_journals.plot(kind="bar", ax=ax)
ax.set_ylabel("Number of Papers")
st.pyplot(fig)

# Simple word frequency in titles
st.subheader("🔤 Most Frequent Words in Titles")
titles = " ".join(filtered_df["title"].dropna().astype(str)).lower()
words = re.findall(r"\b[a-z]{4,}\b", titles)  # only words with 4+ letters
common_words = Counter(words).most_common(10)

if common_words:
    words_df = pd.DataFrame(common_words, columns=["Word", "Frequency"])
    fig, ax = plt.subplots()
    ax.bar(words_df["Word"], words_df["Frequency"])
    ax.set_ylabel("Frequency")
    st.pyplot(fig)
else:
    st.write("No title data available.")

# Distribution by source
st.subheader("📚 Distribution by Source")
if "source_x" in filtered_df.columns:
    top_sources = filtered_df["source_x"].value_counts().head(10)
    fig, ax = plt.subplots()
    top_sources.plot(kind="bar", ax=ax)
    ax.set_ylabel("Number of Papers")
    st.pyplot(fig)
else:
    st.write("No source information available.")

# -------------------------------
# 4. Show sample data
# -------------------------------
st.subheader("🔍 Sample Data")
st.write(filtered_df.head(10))
