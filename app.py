
import streamlit as st
import pandas as pd
import subprocess
import sys

# Install Plotly if it is missing
try:
    import plotly.express as px
except ModuleNotFoundError:
    subprocess.check_call([
        sys.executable, "-m", "pip", "install", "plotly"
    ])
    import plotly.express as px

from pathlib import Path

# ==================================================
# 1. PAGE CONFIGURATION
# ==================================================
st.set_page_config(
    page_title="Sales Intelligence & Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==================================================
# 2. DESIGN AND THEME
# ==================================================
st.markdown("""
<style>
.stApp {
    background-color: #061B2E;
    color: #FFFFFF;
}

header[data-testid="stHeader"] {
    background-color: #061B2E;
}

section[data-testid="stSidebar"] {
    background-color: #073B70;
}

section[data-testid="stSidebar"] * {
    color: #FFFFFF;
}

h1, h2, h3, p, label {
    color: #FFFFFF;
}

[data-testid="stMetric"] {
    background-color: #0D304B;
    border: 1px solid #174B70;
    padding: 15px;
    border-radius: 12px;
}

[data-testid="stMetricLabel"] {
    color: #AFC9DF;
}

[data-testid="stMetricValue"] {
    color: #FFFFFF;
}

div[data-testid="stPlotlyChart"] {
    background-color: #0A263D;
    border-radius: 12px;
    padding: 8px;
}

hr {
    border-color: #24445D;
}

</style>
""", unsafe_allow_html=True)

# ==================================================
# 3. LOAD DATA
# ==================================================
DATA_PATH = Path("data/processed/sales_cleaned.csv")

@st.cache_data
def load_data():
    data = pd.read_csv(DATA_PATH)
    data["Order Date"] = pd.to_datetime(data["Order Date"])
    data["Ship Date"] = pd.to_datetime(data["Ship Date"])
    return data

if not DATA_PATH.exists():
    st.error("Dataset not found. Check data/processed/sales_cleaned.csv")
    st.stop()

df = load_data()

# ==================================================
# 4. SIDEBAR
# ==================================================
st.sidebar.markdown("# 📊")
st.sidebar.markdown("## SALES ANALYTICS")
st.sidebar.caption("Business Intelligence Dashboard")
st.sidebar.divider()

st.sidebar.subheader("Dashboard Filters")

selected_regions = st.sidebar.multiselect(
    "Select Region",
    sorted(df["Region"].dropna().unique()),
    default=sorted(df["Region"].dropna().unique())
)

selected_categories = st.sidebar.multiselect(
    "Select Category",
    sorted(df["Category"].dropna().unique()),
    default=sorted(df["Category"].dropna().unique())
)

selected_segments = st.sidebar.multiselect(
    "Select Customer Segment",
    sorted(df["Segment"].dropna().unique()),
    default=sorted(df["Segment"].dropna().unique())
)

selected_ship_modes = st.sidebar.multiselect(
    "Select Ship Mode",
    sorted(df["Ship Mode"].dropna().unique()),
    default=sorted(df["Ship Mode"].dropna().unique())
)

# ==================================================
# 5. FILTER DATA
# ==================================================
filtered_df = df[
    df["Region"].isin(selected_regions)
    & df["Category"].isin(selected_categories)
    & df["Segment"].isin(selected_segments)
    & df["Ship Mode"].isin(selected_ship_modes)
].copy()

# ==================================================
# 6. PROJECT TITLE - ALWAYS AT THE TOP
# ==================================================
st.markdown("""
<div style="
    padding: 12px 0 8px 0;
">
    <h1 style="
        color: #FFFFFF;
        font-size: 36px;
        margin-bottom: 5px;
    ">
        📊 Sales Intelligence & Analytics
    </h1>
    <p style="
        color: #AFC9DF;
        font-size: 15px;
        margin-top: 0;
    ">
        Business Performance | Sales Trends | Product Insights |
        Customer Analytics
    </p>
</div>
""", unsafe_allow_html=True)

st.divider()

# ==================================================
# 7. TOP DASHBOARD NAVIGATION
# ==================================================
st.markdown("### Dashboard Navigation")

page = st.radio(
    "Choose Dashboard",
    [
        "Home",
        "Sales Analysis",
        "Product Analysis",
        "Customer Analysis"
    ],
    horizontal=True,
    label_visibility="collapsed"
)

st.divider()

# ==================================================
# 8. COMMON CALCULATIONS
# ==================================================
if filtered_df.empty:
    st.warning("No records found. Please change your filters.")
    st.stop()

total_sales = filtered_df["Sales"].sum()
total_profit = filtered_df["Profit"].sum()
total_orders = filtered_df["Order ID"].nunique()
total_customers = filtered_df["Customer ID"].nunique()
total_quantity = filtered_df["Quantity"].sum()

profit_margin = (
    total_profit / total_sales * 100 if total_sales else 0
)

chart_theme = "plotly_dark"

# ==================================================
# 9. HOME DASHBOARD
# ==================================================
if page == "Home":

    st.header("🏠 Home Dashboard")
    st.caption("Overall Business Performance Overview")

    k1, k2, k3, k4, k5, k6 = st.columns(6)

    k1.metric("💰 Total Sales", f"${total_sales:,.0f}")
    k2.metric("📈 Total Profit", f"${total_profit:,.0f}")
    k3.metric("🛒 Total Orders", f"{total_orders:,}")
    k4.metric("👥 Customers", f"{total_customers:,}")
    k5.metric("📦 Quantity Sold", f"{total_quantity:,}")
    k6.metric("🎯 Profit Margin", f"{profit_margin:.2f}%")

    st.divider()

    filtered_df["Order Month"] = (
        filtered_df["Order Date"].dt.to_period("M").astype(str)
    )

    monthly = (
        filtered_df.groupby("Order Month", as_index=False)
        .agg(Sales=("Sales", "sum"), Profit=("Profit", "sum"))
    )

    # ROW 1
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Monthly Sales Trend")

        fig = px.line(
            monthly,
            x="Order Month",
            y="Sales",
            markers=True,
            template=chart_theme,
            color_discrete_sequence=["#00C2FF"]
        )
        st.plotly_chart(fig, width="stretch")

    with col2:
        st.subheader("Sales by Category")

        category_sales = (
            filtered_df.groupby("Category", as_index=False)["Sales"].sum()
        )

        fig = px.bar(
            category_sales,
            x="Category",
            y="Sales",
            color="Category",
            template=chart_theme
        )
        st.plotly_chart(fig, width="stretch")

    # ROW 2
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Top 10 States by Sales")

        state_sales = (
            filtered_df.groupby("State", as_index=False)["Sales"]
            .sum()
            .nlargest(10, "Sales")
            .sort_values("Sales")
        )

        fig = px.bar(
            state_sales,
            x="Sales",
            y="State",
            orientation="h",
            template=chart_theme,
            color="Sales",
            color_continuous_scale="Blues"
        )
        st.plotly_chart(fig, width="stretch")

    with col2:
        st.subheader("Profit by Region")

        region_profit = (
            filtered_df.groupby("Region", as_index=False)["Profit"].sum()
        )

        fig = px.bar(
            region_profit,
            x="Region",
            y="Profit",
            color="Region",
            template=chart_theme
        )
        st.plotly_chart(fig, width="stretch")

    # ROW 3
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Customer Segment Distribution")

        segment_sales = (
            filtered_df.groupby("Segment", as_index=False)["Sales"].sum()
        )

        fig = px.pie(
            segment_sales,
            names="Segment",
            values="Sales",
            hole=0.5,
            template=chart_theme
        )
        st.plotly_chart(fig, width="stretch")

    with col2:
        st.subheader("Top 10 Products by Sales")

        top_products = (
            filtered_df.groupby("Product Name", as_index=False)["Sales"]
            .sum()
            .nlargest(10, "Sales")
            .sort_values("Sales")
        )

        fig = px.bar(
            top_products,
            x="Sales",
            y="Product Name",
            orientation="h",
            template=chart_theme
        )
        st.plotly_chart(fig, width="stretch")


# ==================================================
# 10. SALES ANALYSIS DASHBOARD
# ==================================================
elif page == "Sales Analysis":

    st.header("📈 Sales Analysis")
    st.caption("Revenue Trends and Regional Sales Performance")

    c1, c2, c3 = st.columns(3)

    c1.metric("Total Revenue", f"${total_sales:,.0f}")
    c2.metric(
        "Average Order Value",
        f"${total_sales / total_orders:,.2f}" if total_orders else "$0"
    )
    c3.metric("Total Profit", f"${total_profit:,.0f}")

    st.divider()

    filtered_df["Order Month"] = (
        filtered_df["Order Date"].dt.to_period("M").astype(str)
    )

    monthly = (
        filtered_df.groupby("Order Month", as_index=False)
        .agg(Sales=("Sales", "sum"), Profit=("Profit", "sum"))
    )

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Monthly Revenue Trend")
        fig = px.line(
            monthly, x="Order Month", y="Sales",
            markers=True, template=chart_theme
        )
        st.plotly_chart(fig, width="stretch")

    with col2:
        st.subheader("Monthly Profit Trend")
        fig = px.bar(
            monthly, x="Order Month", y="Profit",
            template=chart_theme
        )
        st.plotly_chart(fig, width="stretch")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Sales by Region")
        region_sales = (
            filtered_df.groupby("Region", as_index=False)["Sales"].sum()
        )
        fig = px.pie(
            region_sales, names="Region", values="Sales",
            hole=0.45, template=chart_theme
        )
        st.plotly_chart(fig, width="stretch")

    with col2:
        st.subheader("Top 10 States by Revenue")
        state_sales = (
            filtered_df.groupby("State", as_index=False)["Sales"]
            .sum().nlargest(10, "Sales")
        )
        fig = px.bar(
            state_sales, x="Sales", y="State",
            orientation="h", template=chart_theme
        )
        st.plotly_chart(fig, width="stretch")

    st.subheader("Sales by Shipping Mode")
    ship_sales = (
        filtered_df.groupby("Ship Mode", as_index=False)["Sales"].sum()
    )
    fig = px.bar(
        ship_sales, x="Ship Mode", y="Sales",
        color="Ship Mode", template=chart_theme
    )
    st.plotly_chart(fig, width="stretch")


# ==================================================
# 11. PRODUCT ANALYSIS DASHBOARD
# ==================================================
elif page == "Product Analysis":

    st.header("📦 Product Analysis")
    st.caption("Category, Sub-Category and Product Performance")

    product_data = (
        filtered_df.groupby("Product Name", as_index=False)
        .agg(
            Sales=("Sales", "sum"),
            Profit=("Profit", "sum"),
            Quantity=("Quantity", "sum")
        )
    )

    category_data = (
        filtered_df.groupby("Category", as_index=False)
        .agg(Sales=("Sales", "sum"), Profit=("Profit", "sum"))
    )

    c1, c2, c3 = st.columns(3)
    c1.metric("Product Sales", f"${total_sales:,.0f}")
    c2.metric("Units Sold", f"{total_quantity:,}")
    c3.metric("Product Profit", f"${total_profit:,.0f}")

    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Sales by Category")
        fig = px.bar(
            category_data, x="Category", y="Sales",
            color="Category", template=chart_theme
        )
        st.plotly_chart(fig, width="stretch")

    with col2:
        st.subheader("Profit by Category")
        fig = px.bar(
            category_data, x="Category", y="Profit",
            color="Category", template=chart_theme
        )
        st.plotly_chart(fig, width="stretch")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Sub-Category Performance")
        subcategory = (
            filtered_df.groupby("Sub-Category", as_index=False)["Sales"]
            .sum().sort_values("Sales")
        )
        fig = px.bar(
            subcategory, x="Sales", y="Sub-Category",
            orientation="h", template=chart_theme
        )
        st.plotly_chart(fig, width="stretch")

    with col2:
        st.subheader("Top 10 Products")
        top_products = (
            product_data.nlargest(10, "Sales").sort_values("Sales")
        )
        fig = px.bar(
            top_products, x="Sales", y="Product Name",
            orientation="h", template=chart_theme
        )
        st.plotly_chart(fig, width="stretch")

    st.subheader("Product Performance Details")
    st.dataframe(
        product_data.sort_values("Sales", ascending=False),
        width="stretch"
    )


# ==================================================
# 12. CUSTOMER ANALYSIS DASHBOARD
# ==================================================
elif page == "Customer Analysis":

    st.header("👥 Customer Analysis")
    st.caption("Customer Segments, Purchasing Behaviour and Insights")

    customer_data = (
        filtered_df.groupby(
            ["Customer ID", "Customer Name", "Segment"],
            as_index=False
        )
        .agg(
            Sales=("Sales", "sum"),
            Orders=("Order ID", "nunique"),
            Quantity=("Quantity", "sum"),
            Profit=("Profit", "sum")
        )
    )

    c1, c2, c3 = st.columns(3)

    c1.metric("Total Customers", f"{total_customers:,}")
    c2.metric("Customer Sales", f"${total_sales:,.0f}")
    c3.metric(
        "Average Customer Sales",
        f"${total_sales / total_customers:,.2f}"
        if total_customers else "$0"
    )

    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Sales by Customer Segment")
        segment_sales = (
            filtered_df.groupby("Segment", as_index=False)["Sales"].sum()
        )
        fig = px.pie(
            segment_sales, names="Segment", values="Sales",
            hole=0.5, template=chart_theme
        )
        st.plotly_chart(fig, width="stretch")

    with col2:
        st.subheader("Orders by Customer Segment")
        segment_orders = (
            filtered_df.groupby("Segment", as_index=False)["Order ID"]
            .nunique()
        )
        fig = px.bar(
            segment_orders, x="Segment", y="Order ID",
            color="Segment", template=chart_theme
        )
        st.plotly_chart(fig, width="stretch")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Top 10 Customers by Sales")
        top_customers = (
            customer_data.nlargest(10, "Sales").sort_values("Sales")
        )
        fig = px.bar(
            top_customers, x="Sales", y="Customer Name",
            orientation="h", template=chart_theme
        )
        st.plotly_chart(fig, width="stretch")

    with col2:
        st.subheader("Customer Sales vs Profit")
        fig = px.scatter(
            customer_data,
            x="Sales",
            y="Profit",
            color="Segment",
            size="Orders",
            hover_name="Customer Name",
            template=chart_theme
        )
        st.plotly_chart(fig, width="stretch")

    st.subheader("Customer Details")
    st.dataframe(
        customer_data.sort_values("Sales", ascending=False),
        width="stretch"
    )


# ==================================================
# 13. FOOTER
# ==================================================
st.divider()

st.caption(
    "Sales Intelligence & Analytics | "
    "Python | Pandas | PostgreSQL | Plotly | Streamlit"
)
