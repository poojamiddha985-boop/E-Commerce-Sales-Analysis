import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime

st.set_page_config(
    page_title="Amazon Sales",
    page_icon="🛒",
    layout="wide"
)

st.markdown("""
<style>

/* Main Page */
.main {
    background-color: #0E1117;
}

/* Dashboard Title */
h1 {
    color: #00E5FF;
    text-align: center;
    font-weight: bold;
}

/* Section Headings */
h2, h3 {
    color: #FFD700;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #1C1C1C;
}

/* Metric Cards */
div[data-testid="metric-container"] {
    background-color: #1F2937;
    border: 1px solid #3B82F6;
    padding: 15px;
    border-radius: 12px;
    box-shadow: 0px 3px 8px rgba(0,0,0,0.4);
}

/* Metric Labels */
div[data-testid="metric-container"] label {
    color: white !important;
}

/* Metric Values */
div[data-testid="metric-container"] div {
    color: #00E5FF !important;
    font-weight: bold;
}

/* Download Button */
.stDownloadButton>button {
    background-color: #2563EB;
    color: white;
    border-radius: 8px;
    font-weight: bold;
    width: 100%;
}

.stDownloadButton>button:hover {
    background-color: #1D4ED8;
}

</style>
""", unsafe_allow_html=True)

st.markdown("""
<div style="
background: linear-gradient(90deg,#FF9900,#146EB4);
padding:20px;
border-radius:15px;
text-align:center;
margin-bottom:20px;
">

<h1 style="
color:white;
font-size:42px;
font-weight:bold;
margin-bottom:5px;
">
🛒 Amazon Sales 
</h1>

<p style="color:white;font-size:20px;">
Interactive Sales Analysis using Python, Streamlit & Plotly
</p>

</div>
""", unsafe_allow_html=True)

# Load Data
df = pd.read_csv("data/Amazon_Sales_Cleaned.csv")

st.success("Dataset Loaded Successfully!")

st.sidebar.header("📌 Filters")

month = st.sidebar.selectbox(
    "Select Month",
    ["All"] + sorted(df["Month"].unique().tolist())
)

year = st.sidebar.selectbox(
    "Select Year",
    ["All"] + sorted(df["Year"].unique().tolist())
)

category = st.sidebar.selectbox(
    "Select Category",
    ["All"] + sorted(df["Category"].dropna().unique().tolist())
)

state = st.sidebar.selectbox(
    "Select State",
    ["All"] + sorted(df["ship-state"].dropna().unique().tolist())
)

st.sidebar.markdown("---")

st.sidebar.info("""
**🛒 Amazon Sales Dashboard**

👩‍💻 Developed by **Pooja**

📊 Built with Streamlit + Plotly + Python
""")

# Create a copy
filtered_df = df.copy()

# Month Filter
if month != "All":
    filtered_df = filtered_df[filtered_df["Month"] == month]

# Year Filter
if year != "All":
    filtered_df = filtered_df[filtered_df["Year"] == year]

# Category Filter
if category != "All":
    filtered_df = filtered_df[filtered_df["Category"] == category]

# State Filter
if state != "All":
    filtered_df = filtered_df[filtered_df["ship-state"] == state]

st.subheader("📊 Key Performance Indicators")

col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    total_sales = filtered_df["Amount"].sum()
    st.metric("💰 Total Sales",f"₹ {total_sales:,.2f}")

with col2:
    st.metric("📦 Total Orders",f"{len(filtered_df):,}")

with col3:
    st.metric("🛍️ Total Quantity",f"{int(filtered_df['Qty'].sum()):,}")

with col4:
    st.metric("📂 Categories",filtered_df["Category"].nunique())

with col5:
    avg_order = filtered_df["Amount"].sum() / len(filtered_df)

    st.metric(
        "💵 Avg Order Value",
        f"₹ {avg_order:,.2f}"
    )

st.markdown("---")
st.subheader("📈 Monthly Sales Trend")

monthly_sales = (
    filtered_df.groupby("Month")["Amount"]
    .sum()
    .reset_index()
)

month_order = ["March", "April", "May", "June"]

monthly_sales["Month"] = pd.Categorical(
    monthly_sales["Month"],
    categories=month_order,
    ordered=True
)

monthly_sales = monthly_sales.sort_values("Month")

fig = px.line(
    monthly_sales,
    x="Month",
    y="Amount",
    markers=True,
    title="Monthly Sales Trend"
)

fig.update_layout(
    yaxis_title="Sales (₹)"
)

fig.update_yaxes(
    tickprefix="₹ "
)

fig.update_traces(
    hovertemplate="<b>Month: %{x}</b><br>Sales: ₹ %{y:,.2f}<extra></extra>"
)

fig.update_traces(
    mode="lines+markers",
    line=dict(width=4),
    marker=dict(size=10)
)

fig.update_layout(
    height=450,
    title_x=0.3
)

fig.update_layout(
    margin=dict(
        l=20,
        r=20,
        t=50,
        b=20
    )
)

st.plotly_chart(fig, use_container_width=True)

st.markdown("---")
st.subheader("📊 Category-wise Sales")

category_sales = (
    filtered_df.groupby("Category")["Amount"]
    .sum()
    .reset_index()
)

fig = px.bar(
    category_sales,
    x="Category",
    y="Amount",
    color="Amount",
    text="Amount",
    title="Category-wise Sales"
)

fig.update_traces(
    texttemplate="₹ %{y:,.0f}",
    textposition="outside"
)

fig.update_layout(
    yaxis_title="Sales (₹)"
)

fig.update_yaxes(
    tickprefix="₹ "
)

fig.update_traces(
    hovertemplate="<b>%{x}</b><br>Sales: ₹ %{y:,.2f}<extra></extra>"
)

filtered_df.groupby("Category")["Amount"].sum()

fig.update_layout(
    height=450,
    title_x=0.3
)

st.plotly_chart(fig, use_container_width=True)

st.markdown("---")
st.subheader("📍 Top 10 States by Sales")

state_sales = (
    filtered_df.groupby("ship-state")["Amount"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)

fig = px.bar(
    state_sales,
    x="Amount",
    y="ship-state",
    orientation="h",
    color="Amount",
    text="Amount",
    title="Top 10 States by Sales",
     category_orders={
        "ship-state": state_sales["ship-state"].tolist()
    }
)

fig.update_layout(
    xaxis_title="Sales (₹)",
    yaxis_title="State"
)

fig.update_xaxes(
    tickprefix="₹ "
)

fig.update_traces(
    texttemplate="₹ %{x:,.0f}",
    textposition="outside",
    hovertemplate="<b>%{y}</b><br>Sales: ₹ %{x:,.2f}<extra></extra>"
)

fig.update_layout(
    height=500,
    title_x=0.3
)

st.plotly_chart(fig, use_container_width=True)

st.markdown("---")
st.subheader("🍩 Order Status Distribution")

status_data = (
    filtered_df["Status"]
    .value_counts()
    .reset_index()
)

status_data.columns = ["Status", "Orders"]

fig = px.pie(
    status_data,
    names="Status",
    values="Orders",
    hole=0.5,
    title="Order Status Distribution"
)

fig.update_traces(
    textposition="inside",
    textinfo="percent+label",
    hovertemplate="<b>%{label}</b><br>Orders: %{value}<br>Percentage: %{percent}<extra></extra>"
)

fig.update_layout(
    height=500,
    title_x=0.3,
    showlegend=True
)

st.plotly_chart(fig, use_container_width=True)

st.markdown("---")
st.subheader("🚚 Courier Status Distribution")

courier_data = (
    filtered_df["Courier Status"]
    .dropna()
    .value_counts()
    .reset_index()
)

courier_data.columns = ["Courier Status", "Orders"]

fig = px.pie(
    courier_data,
    names="Courier Status",
    values="Orders",
    hole=0.5,
    title="Courier Status Distribution"
)

fig.update_traces(
    textposition="inside",
    textinfo="percent+label",
    hovertemplate="<b>%{label}</b><br>Orders: %{value}<br>Percentage: %{percent}<extra></extra>"
)

fig.update_layout(
    height=500,
    title_x=0.3,
    showlegend=True
)

st.plotly_chart(fig, use_container_width=True)

st.markdown("---")
st.subheader("📦 Fulfilment Analysis")

fulfilment_data = (
    filtered_df["Fulfilment"]
    .dropna()
    .value_counts()
    .reset_index()
)

fulfilment_data.columns = ["Fulfilment", "Orders"]

fig = px.bar(
    fulfilment_data,
    x="Fulfilment",
    y="Orders",
    color="Fulfilment",
    text="Orders",
    title="Orders by Fulfilment Type"
)

fig.update_layout(
    xaxis_title="Fulfilment Type",
    yaxis_title="Number of Orders"
)

fig.update_traces(
    textposition="outside",
    hovertemplate="<b>%{x}</b><br>Orders: %{y:,}<extra></extra>"
)

fig.update_layout(
    height=450,
    title_x=0.3
)

st.plotly_chart(fig, use_container_width=True)

st.markdown("---")
st.subheader("🛍️ B2B vs B2C Orders")

b2b_data = (
    filtered_df["B2B"]
    .value_counts()
    .reset_index()
)

b2b_data.columns = ["Order Type", "Orders"]

b2b_data["Order Type"] = b2b_data["Order Type"].replace({
    True: "B2B",
    False: "B2C"
})

fig = px.pie(
    b2b_data,
    names="Order Type",
    values="Orders",
    hole=0.5,
    title="B2B vs B2C Orders"
)

fig.update_traces(
    textposition="inside",
    textinfo="percent+label",
    hovertemplate="<b>%{label}</b><br>Orders: %{value:,}<br>Percentage: %{percent}<extra></extra>"
)

fig.update_layout(
    height=500,
    title_x=0.3
)

st.plotly_chart(fig, use_container_width=True)

st.markdown("---")
st.subheader("👕 Size-wise Orders Analysis")

size_data = (
    filtered_df.groupby("Size")["Qty"]
    .sum()
    .reset_index()
)

size_order = [
    "XS", "S", "M", "L", "XL",
    "XXL", "3XL", "4XL", "5XL", "6XL", "Free"
]

size_data["Size"] = pd.Categorical(
    size_data["Size"],
    categories=size_order,
    ordered=True
)

size_data = size_data.sort_values("Size")

fig = px.bar(
    size_data,
    x="Size",
    y="Qty",
    color="Qty",
    text="Qty",
    title="Quantity Sold by Size"
)

fig.update_layout(
    xaxis_title="Size",
    yaxis_title="Quantity Sold"
)

fig.update_traces(
    textposition="outside",
    hovertemplate="<b>Size: %{x}</b><br>Quantity: %{y:,}<extra></extra>"
)

fig.update_layout(
    height=450,
    title_x=0.3
)

st.plotly_chart(fig, use_container_width=True)

st.markdown("---")
st.subheader("🏙️ Top 10 Cities by Sales")

city_sales = (
    filtered_df.groupby("ship-city")["Amount"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)

fig = px.bar(
    city_sales,
    x="Amount",
    y="ship-city",
    orientation="h",
    color="Amount",
    text="Amount",
    title="Top 10 Cities by Sales"
)

fig.update_layout(
    xaxis_title="Sales (₹)",
    yaxis_title="City"
)

fig.update_xaxes(
    tickprefix="₹ "
)

fig.update_traces(
    texttemplate="₹ %{x:,.0f}",
    textposition="outside",
    hovertemplate="<b>%{y}</b><br>Sales: ₹ %{x:,.2f}<extra></extra>"
)

fig.update_yaxes(
    categoryorder="total ascending"
)

fig.update_layout(
    height=500,
    title_x=0.3
)

st.plotly_chart(fig, use_container_width=True)

st.markdown("---")
st.subheader("📋 Filtered Amazon Sales Data")

st.dataframe(
    filtered_df,
    use_container_width=True
)

csv = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="⬇️ Download Filtered Data",
    data=csv,
    file_name="Filtered_Amazon_Sales.csv",
    mime="text/csv"
)

st.markdown("---")

st.caption(
    "📌 Developed by Pooja | Amazon Sales Dashboard | Streamlit + Python + Plotly"
)

st.caption(
    f"📌 Developed by Pooja | Last Updated: {datetime.now().strftime('%d-%m-%Y')}"
)