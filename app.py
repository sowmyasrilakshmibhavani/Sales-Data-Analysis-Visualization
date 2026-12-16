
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
