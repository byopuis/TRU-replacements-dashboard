import streamlit as st
import pandas as pd
from parser import parse_file

st.title("Rectifier Progress Report")
#st.write(parse_file("data.txt"))
#st.dataframe(df, use_container_width=True)
data = parse_file("data.txt")
df = pd.DataFrame(data)

# ---------------- SUMMARY ----------------
st.header("Executive Summary")

total_sites = len(df)
visited = df[df["Visited"] == True]
not_visited = df[df["Visited"] == False]

col1, col2 = st.columns(2)

col1.metric("Visited Sites", len(visited))
col2.metric("Not Visited Sites", len(not_visited))

st.divider()

st.metric("Total Tasks Completed", df["Completed"].sum())
st.metric("Total Tasks Pending", df["Pending"].sum())

# ---------------- TABLE ----------------
st.header("Site Overview")
st.dataframe(df)

# ---------------- VISUALS ----------------
st.header("Progress % per Site")
st.bar_chart(df.set_index("Site")["Progress %"])

st.header("Pending Tasks per Site")
st.bar_chart(df.set_index("Site")["Pending"])

# ---------------- NOT VISITED ----------------
st.header("Not Visited Sites")
st.dataframe(not_visited)