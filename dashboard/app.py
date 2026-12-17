import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(
    page_title="Zomato Analytics",
    page_icon="🍽️",
    layout="wide"
)

st.markdown("""
<style>
.stApp {background-color:#f5f7fb;}
[data-testid="stMetric"] {
 background:white;
 padding:20px;
 border-radius:12px;
 border:1px solid #e5e7eb;
}
h1 {color:#b91c1c;}
</style>
""", unsafe_allow_html=True)

df = pd.read_csv("dataset/zomato.csv")

st.title("🍽️ ZOMATO RESTAURANT ANALYTICS")
st.caption("BUSINESS INTELLIGENCE | DATA ANALYTICS PORTFOLIO")

st.info("Portfolio demonstration: this dashboard uses automatically generated sample data, not actual Zomato business records.")

# Sidebar filters
st.sidebar.title("Dashboard Filters")

locations = st.sidebar.multiselect(
    "Select Location",
    sorted(df.location.unique()),
    default=sorted(df.location.unique())
)

orders = st.sidebar.multiselect(
    "Online Order",
    sorted(df.online_order.unique()),
    default=sorted(df.online_order.unique())
)

filtered = df[
    df.location.isin(locations) &
    df.online_order.isin(orders)
].copy()

# KPI section
a, b, c, d = st.columns(4)

a.metric("Total Restaurants", f"{len(filtered):,}")
b.metric("Average Rating", f"{filtered.rate.mean():.2f} / 5" if len(filtered) else "N/A")
c.metric("Total Votes", f"{filtered.votes.sum():,}")
d.metric("Online Order %",
         f"{(filtered.online_order.eq('Yes').mean()*100):.1f}%" if len(filtered) else "N/A")

st.divider()

# Charts
left, right = st.columns(2)

with left:
    st.subheader("Restaurant Distribution by Location")
    location_data = filtered.location.value_counts().reset_index()
    location_data.columns = ["Location", "Restaurants"]
    fig = px.bar(
        location_data,
        x="Restaurants",
        y="Location",
        orientation="h",
        color="Restaurants",
        template="plotly_white"
    )
    st.plotly_chart(fig, use_container_width=True)

with right:
    st.subheader("Cuisine Popularity")
    cuisine_data = filtered.cuisines.value_counts().reset_index()
    cuisine_data.columns = ["Cuisine", "Restaurants"]
    fig = px.pie(
        cuisine_data,
        names="Cuisine",
        values="Restaurants",
        hole=0.5,
        template="plotly_white"
    )
    st.plotly_chart(fig, use_container_width=True)

left, right = st.columns(2)

with left:
    st.subheader("Customer Rating Distribution")
    fig = px.histogram(
        filtered,
        x="rate",
        nbins=20,
        color_discrete_sequence=["#b91c1c"],
        template="plotly_white"
    )
    st.plotly_chart(fig, use_container_width=True)

with right:
    st.subheader("Online Order Availability")
    order_data = filtered.online_order.value_counts().reset_index()
    order_data.columns = ["Online Order", "Restaurants"]
    fig = px.bar(
        order_data,
        x="Online Order",
        y="Restaurants",
        color="Online Order",
        template="plotly_white"
    )
    st.plotly_chart(fig, use_container_width=True)

st.subheader("Top 10 Restaurants by Votes")
top = filtered.nlargest(10, "votes")
st.dataframe(
    top[["name", "location", "cuisines", "rate", "votes", "online_order"]],
    use_container_width=True,
    hide_index=True
)

st.subheader("Restaurant Data Explorer")
st.dataframe(filtered, use_container_width=True, hide_index=True)

st.download_button(
    "Download Filtered Data",
    filtered.to_csv(index=False).encode("utf-8"),
    "restaurant_analysis.csv",
    "text/csv"
)

st.caption("Created with Python, Pandas, Streamlit and Plotly | Data Analyst Portfolio")
