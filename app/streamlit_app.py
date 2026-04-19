import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from wordcloud import WordCloud

st.set_page_config(page_title="Poll Results Visualizer", layout="wide")

st.title("📊 Poll Results Visualizer Dashboard")

df = pd.read_csv("outputs/cleaned_poll_data.csv")
df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

st.sidebar.header("Filters")

regions = st.sidebar.multiselect(
    "Select Region",
    options=df["Region"].dropna().unique(),
    default=list(df["Region"].dropna().unique())
)

age_groups = st.sidebar.multiselect(
    "Select Age Group",
    options=df["Age_Group"].dropna().unique(),
    default=list(df["Age_Group"].dropna().unique())
)

filtered_df = df[(df["Region"].isin(regions)) & (df["Age_Group"].isin(age_groups))]

st.subheader("Filtered Data Preview")
st.dataframe(filtered_df.head(20))

st.subheader("Option Vote Counts")
vote_counts = filtered_df["Selected_Option"].value_counts()
st.bar_chart(vote_counts)

st.subheader("Satisfaction Distribution")
fig1, ax1 = plt.subplots()
filtered_df["Satisfaction"].plot(kind="hist", bins=5, ax=ax1)
st.pyplot(fig1)

st.subheader("Daily Responses")
daily = filtered_df.groupby(filtered_df["Date"].dt.date).size()
st.line_chart(daily)

st.subheader("Feedback Word Cloud")
text = " ".join(filtered_df["Feedback"].astype(str).tolist())
if text.strip():
    wc = WordCloud(width=900, height=400, background_color="white").generate(text)
    fig2, ax2 = plt.subplots(figsize=(12, 5))
    ax2.imshow(wc, interpolation="bilinear")
    ax2.axis("off")
    st.pyplot(fig2)
else:
    st.info("No feedback available.")