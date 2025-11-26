import streamlit as st
import pandas as pd

st.set_page_config(page_title="Government Data Dashboard", layout="wide")

# -------------------------
# CSS DARK THEME
# -------------------------
st.markdown(
    """
    <style>
    /* Main page background */
    .stApp {
        background-color: #000000;
        color: #ffffff;
    }

    /* Sidebar background */
    [data-testid="stSidebar"] {
        background-color: #0d0d0d;
        color: #ffffff;
    }

    /* Boxes / containers */
    .stDataFrame, .stButton, .stDownloadButton {
        background-color: #1a1a1a !important;
        color: #ffffff !important;
    }

    /* Header */
    h1 {
        color: #ffffff;
    }

    /* Table header */
    .css-1lcbmhc th {
        background-color: #333333 !important;
        color: #ffffff !important;
    }

    /* Table rows */
    .css-1lcbmhc td {
        background-color: #111111 !important;
        color: #ffffff !important;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# -------------------------
# Load CSV
# -------------------------
@st.cache_data
def load_data():
    return pd.read_csv("bbb.csv")

df = load_data()

# Ensure website column exists
if "website" not in df.columns:
    df["website"] = ""

st.title("📊 Government Data Dashboard")

# -------------------------
# TOP FILTERS (Search + Sort)
# -------------------------

# Space above filters
st.markdown("### 🔍 Search & Sort")

col1, col2 = st.columns([4, 1])

with col1:
    search_term = st.text_input("Search anything:", placeholder="Search by name, phone, email, website...")

with col2:
    sort_alpha = st.checkbox("Sort A → Z", help="Sort by Company Name")

# -------------------------
# SIDEBAR (Future filters)
# -------------------------
st.sidebar.header("Additional Filters (Coming Soon)")
st.sidebar.write("More filtering options will appear here.")

# -------------------------
# Apply search + sort
# -------------------------
filtered_df = df.copy()

# Search filter
if search_term:
    filtered_df = filtered_df[
        filtered_df.apply(lambda row: search_term.lower() in row.to_string().lower(), axis=1)
    ]

# Sorting
if sort_alpha:
    # Try to sort by first available name-like column
    name_cols = [col for col in df.columns if "name" in col.lower()]
    if name_cols:
        filtered_df = filtered_df.sort_values(by=name_cols[0], ascending=True)

# -------------------------
# Display table
# -------------------------
st.subheader("📁 Filtered Data")
st.dataframe(filtered_df, use_container_width=True)

# -------------------------
# Download button
# -------------------------
st.download_button(
    label="⬇ Download Filtered CSV",
    data=filtered_df.to_csv(index=False),
    file_name="filtered_data.csv",
    mime="text/csv",
)
