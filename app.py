
from pathlib import Path

import streamlit as st
import pandas as pd
import plotly.express as px


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Sales Data Analysis & Visualization",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)


# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "processed" / "sales_cleaned.csv"

@st.cache_data
def load_data():
    df = pd.read_csv(DATA_FILE)

    df["Order Date"] = pd.to_datetime(
        df["Order Date"], errors="coerce"
    )
    df["Ship Date"] = pd.to_datetime(
        df["Ship Date"], errors="coerce"
    )

    numeric_columns = [
        "Sales", "Profit", "Quantity", "Discount"
    ]

    for column in numeric_columns:
        df[column] = pd.to_numeric(
            df[column], errors="coerce"
        )

    return df


try:
    df = load_data()
except Exception as error:
    st.error(f"Unable to load the sales dataset: {error}")
    st.stop()


# --------------------------------------------------
# COLOR THEME AND CUSTOM CSS
# --------------------------------------------------

BG_COLOR = "#061B2E"
CARD_COLOR = "#0D304B"
CHART_COLOR = "#0A263D"
ACCENT_COLOR = "#38BDF8"
TEXT_COLOR = "#FFFFFF"

st.markdown("""
<style>
    .stApp {
        background-color: #061B2E;
        color: white;
    }

    [data-testid="stSidebar"] {
        background-color: #073B70;
    }

    .main-title {
        color: #FFFFFF;
        font-size: 34px;
        font-weight: 800;
        text-align: center;
        padding: 12px 0 5px 0;
    }

    .sub-title {
        color: #B9D8F0;
        text-align: center;
        font-size: 15px;
        margin-bottom: 20px;
    }

    .kpi-card {
        background-color: #0D304B;
        border: 1px solid #245477;
        border-radius: 12px;
        padding: 18px 12px;
        text-align: center;
        min-height: 110px;
    }

    .kpi-label {
        color: #B9D8F0;
        font-size: 14px;
        font-weight: 600;
    }

    .kpi-value {
        color: #38BDF8;
        font-size: 25px;
        font-weight: 800;
        margin-top: 8px;
    }

    h1, h2, h3 {
        color: white !important;
    }

    div[data-testid="stPlotlyChart"] {
        background-color: #0A263D;
        border-radius: 10px;
        padding: 8px;
    }
</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# PROJECT TITLE
# --------------------------------------------------

st.markdown(
    '<div class="main-title">📊 Sales Data Analysis & Visualization</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="sub-title">Business Intelligence | Sales Performance | Customer Insights</div>',
    unsafe_allow_html=True
)


# --------------------------------------------------
# HORIZONTAL NAVIGATION
# --------------------------------------------------

page = st.radio(
    "Dashboard Navigation",
    [
        "🏠 Home",
        "📈 Sales Analysis",
        "📦 Product Analysis",
        "👥 Customer Analysis"
    ],
    horizontal=True,
    label_visibility="collapsed"
)

st.divider()


# --------------------------------------------------
# SIDEBAR FILTERS
# --------------------------------------------------

st.sidebar.title("🔎 Dashboard Filters")

regions = ["All"] + sorted(df["Region"].dropna().unique().tolist())
categories = ["All"] + sorted(df["Category"].dropna().unique().tolist())
segments = ["All"] + sorted(df["Segment"].dropna().unique().tolist())
ship_modes = ["All"] + sorted(df["Ship Mode"].dropna().unique().tolist())

selected_region = st.sidebar.selectbox("Select Region", regions)
selected_category = st.sidebar.selectbox("Select Category", categories)
selected_segment = st.sidebar.selectbox("Select Customer Segment", segments)
selected_ship_mode = st.sidebar.selectbox("Select Ship Mode", ship_modes)

filtered_df = df.copy()

if selected_region != "All":
    filtered_df = filtered_df[
        filtered_df["Region"] == selected_region
    ]

if selected_category != "All":
    filtered_df = filtered_df[
        filtered_df["Category"] == selected_category
    ]

if selected_segment != "All":
    filtered_df = filtered_df[
        filtered_df["Segment"] == selected_segment
    ]

if selected_ship_mode != "All":
    filtered_df = filtered_df[
        filtered_df["Ship Mode"] == selected_ship_mode
    ]

st.sidebar.divider()
st.sidebar.caption("Sales Data Analysis Project")


# --------------------------------------------------
# KPI FUNCTION
# --------------------------------------------------

def show_kpi(label, value):
    st.markdown(
        f"""
        <div class="kpi-card">
            <div class="kpi-label">{label}</div>
            <div class="kpi-value">{value}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


def show_kpis(data):
    total_sales = data["Sales"].sum()
    total_profit = data["Profit"].sum()
    total_orders = data["Order ID"].nunique()
    total_customers = data["Customer ID"].nunique()
    total_quantity = data["Quantity"].sum()

    profit_margin = (
        (total_profit / total_sales) * 100
        if total_sales else 0
    )

    kpis = [
        ("Total Sales", f"${total_sales:,.2f}"),
        ("Total Profit", f"${total_profit:,.2f}"),
        ("Total Orders", f"{total_orders:,}"),
        ("Total Customers", f"{total_customers:,}"),
        ("Quantity Sold", f"{total_quantity:,}"),
        ("Profit Margin", f"{profit_margin:.2f}%")
    ]

    columns = st.columns(6)

    for column, (label, value) in zip(columns, kpis):
        with column:
            show_kpi(label, value)


# --------------------------------------------------
# CHART THEME
# --------------------------------------------------

def style_chart(fig, title):
    fig.update_layout(
        title=title,
        template="plotly_dark",
        paper_bgcolor=CHART_COLOR,
        plot_bgcolor=CHART_COLOR,
        font=dict(color=TEXT_COLOR),
        title_x=0.03,
        margin=dict(l=20, r=20, t=55, b=30)
    )
    return fig


# --------------------------------------------------
# HOME DASHBOARD
# --------------------------------------------------

if page == "🏠 Home":

    st.header("🏠 Business Overview")

    show_kpis(filtered_df)

    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        monthly = (
            filtered_df.dropna(subset=["Order Date"])
            .assign(Month=lambda x: x["Order Date"].dt.to_period("M").astype(str))
            .groupby("Month", as_index=False)["Sales"]
            .sum()
        )

        fig = px.line(
            monthly,
            x="Month",
            y="Sales",
            markers=True
        )
        st.plotly_chart(
            style_chart(fig, "Monthly Sales Trend"),
            width="stretch"
        )

    with col2:
        category_sales = (
            filtered_df.groupby("Category", as_index=False)["Sales"]
            .sum()
        )

        fig = px.bar(
            category_sales,
            x="Category",
            y="Sales",
            color="Category"
        )
        st.plotly_chart(
            style_chart(fig, "Sales by Category"),
            width="stretch"
        )

    col3, col4 = st.columns(2)

    with col3:
        state_sales = (
            filtered_df.groupby("State", as_index=False)["Sales"]
            .sum()
            .nlargest(10, "Sales")
        )

        fig = px.bar(
            state_sales,
            x="Sales",
            y="State",
            orientation="h"
        )
        st.plotly_chart(
            style_chart(fig, "Top 10 States by Sales"),
            width="stretch"
        )

    with col4:
        region_profit = (
            filtered_df.groupby("Region", as_index=False)["Profit"]
            .sum()
        )

        fig = px.pie(
            region_profit,
            names="Region",
            values="Profit",
            hole=0.45
        )
        st.plotly_chart(
            style_chart(fig, "Profit by Region"),
            width="stretch"
        )

    col5, col6 = st.columns(2)

    with col5:
        segment_sales = (
            filtered_df.groupby("Segment", as_index=False)["Sales"]
            .sum()
        )

        fig = px.pie(
            segment_sales,
            names="Segment",
            values="Sales",
            hole=0.45
        )
        st.plotly_chart(
            style_chart(fig, "Customer Segment Distribution"),
            width="stretch"
        )

    with col6:
        top_products = (
            filtered_df.groupby("Product Name", as_index=False)["Sales"]
            .sum()
            .nlargest(10, "Sales")
        )

        fig = px.bar(
            top_products,
            x="Sales",
            y="Product Name",
            orientation="h"
        )
        st.plotly_chart(
            style_chart(fig, "Top 10 Products"),
            width="stretch"
        )


# --------------------------------------------------
# SALES ANALYSIS
# --------------------------------------------------

elif page == "📈 Sales Analysis":

    st.header("📈 Sales Performance Analysis")

    show_kpis(filtered_df)

    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        monthly = (
            filtered_df.dropna(subset=["Order Date"])
            .assign(Month=lambda x: x["Order Date"].dt.to_period("M").astype(str))
            .groupby("Month", as_index=False)[["Sales", "Profit"]]
            .sum()
        )

        fig = px.line(
            monthly,
            x="Month",
            y=["Sales", "Profit"],
            markers=True
        )
        st.plotly_chart(
            style_chart(fig, "Monthly Sales and Profit Trend"),
            width="stretch"
        )

    with col2:
        region_sales = (
            filtered_df.groupby("Region", as_index=False)["Sales"]
            .sum()
        )

        fig = px.bar(
            region_sales,
            x="Region",
            y="Sales",
            color="Region"
        )
        st.plotly_chart(
            style_chart(fig, "Regional Sales Performance"),
            width="stretch"
        )

    col3, col4 = st.columns(2)

    with col3:
        state_sales = (
            filtered_df.groupby("State", as_index=False)["Sales"]
            .sum()
            .nlargest(10, "Sales")
        )

        fig = px.bar(
            state_sales,
            x="Sales",
            y="State",
            orientation="h"
        )
        st.plotly_chart(
            style_chart(fig, "Top 10 States by Sales"),
            width="stretch"
        )

    with col4:
        shipping = (
            filtered_df.groupby("Ship Mode", as_index=False)["Sales"]
            .sum()
        )

        fig = px.pie(
            shipping,
            names="Ship Mode",
            values="Sales",
            hole=0.4
        )
        st.plotly_chart(
            style_chart(fig, "Sales by Shipping Mode"),
            width="stretch"
        )


# --------------------------------------------------
# PRODUCT ANALYSIS
# --------------------------------------------------

elif page == "📦 Product Analysis":

    st.header("📦 Product Performance Analysis")

    show_kpis(filtered_df)

    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        category = (
            filtered_df.groupby("Category", as_index=False)
            [["Sales", "Profit"]].sum()
        )

        fig = px.bar(
            category,
            x="Category",
            y=["Sales", "Profit"],
            barmode="group"
        )
        st.plotly_chart(
            style_chart(fig, "Category-wise Sales and Profit"),
            width="stretch"
        )

    with col2:
        subcategory = (
            filtered_df.groupby("Sub-Category", as_index=False)
            ["Sales"].sum()
            .sort_values("Sales", ascending=False)
        )

        fig = px.bar(
            subcategory,
            x="Sales",
            y="Sub-Category",
            orientation="h"
        )
        st.plotly_chart(
            style_chart(fig, "Sub-Category Sales Performance"),
            width="stretch"
        )

    top_products = (
        filtered_df.groupby("Product Name", as_index=False)
        [["Sales", "Profit", "Quantity"]].sum()
        .nlargest(10, "Sales")
    )

    fig = px.bar(
        top_products,
        x="Sales",
        y="Product Name",
        orientation="h",
        color="Profit"
    )

    st.plotly_chart(
        style_chart(fig, "Top 10 Products by Sales"),
        width="stretch"
    )

    st.subheader("Product Details")
    st.dataframe(
        top_products,
        width="stretch",
        hide_index=True
    )


# --------------------------------------------------
# CUSTOMER ANALYSIS
# --------------------------------------------------

elif page == "👥 Customer Analysis":

    st.header("👥 Customer Insights & Analysis")

    show_kpis(filtered_df)

    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        segment = (
            filtered_df.groupby("Segment", as_index=False)
            ["Sales"].sum()
        )

        fig = px.pie(
            segment,
            names="Segment",
            values="Sales",
            hole=0.45
        )

        st.plotly_chart(
            style_chart(fig, "Sales by Customer Segment"),
            width="stretch"
        )

    with col2:
        customer_orders = (
            filtered_df.groupby("Segment", as_index=False)
            .agg(Orders=("Order ID", "nunique"))
        )

        fig = px.bar(
            customer_orders,
            x="Segment",
            y="Orders",
            color="Segment"
        )

        st.plotly_chart(
            style_chart(fig, "Orders by Customer Segment"),
            width="stretch"
        )

    top_customers = (
        filtered_df.groupby(
            ["Customer ID", "Customer Name"],
            as_index=False
        )
        .agg(
            Sales=("Sales", "sum"),
            Profit=("Profit", "sum"),
            Orders=("Order ID", "nunique")
        )
        .nlargest(10, "Sales")
    )

    col3, col4 = st.columns(2)

    with col3:
        fig = px.bar(
            top_customers,
            x="Sales",
            y="Customer Name",
            orientation="h"
        )

        st.plotly_chart(
            style_chart(fig, "Top 10 Customers by Sales"),
            width="stretch"
        )

    with col4:
        fig = px.scatter(
            filtered_df,
            x="Sales",
            y="Profit",
            color="Segment",
            hover_data=["Customer Name"]
        )

        st.plotly_chart(
            style_chart(fig, "Customer Sales vs Profit"),
            width="stretch"
        )

    st.subheader("Top Customer Details")

    st.dataframe(
        top_customers,
        width="stretch",
        hide_index=True
    )


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.markdown(
    """
    <div style="text-align:center; color:#B9D8F0; padding:10px;">
        Sales Data Analysis & Visualization |
        Built with Python, Streamlit, Pandas and Plotly
    </div>
    """,
    unsafe_allow_html=True
)
