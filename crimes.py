import streamlit as st
import pandas as pd
import re
import plotly.express as px
import plotly.graph_objects as go
import base64
# -----------------------------
# LOAD BACKGROUND IMAGE
# -----------------------------
def get_base64(file):
    with open(file, "rb") as f:
        data = f.read()
    return base64.b64encode(data).decode()

bin_str = get_base64("background.png")

page_bg = f"""
<style>

.stApp {{
background-image: url("data:image/png;base64,{bin_str}");
background-size: cover;
background-position: center;
background-repeat: no-repeat;
background-attachment: fixed;
}}

.block-container {{
background-color: rgba(0,0,0,0.35);
padding: 2rem;
border-radius: 15px;
color:white;
}}

</style>
"""

st.markdown(page_bg, unsafe_allow_html=True)

st.set_page_config(page_title="Crime Prediction System", layout="wide")

# -----------------------------
# SIDEBAR
# -----------------------------
st.sidebar.title("⚖ Legal Case Dashboard")

menu = st.sidebar.radio(
    "Navigation",
    ["Home","Upload Dataset","Dashboard","About"]
)

# -----------------------------
# NORMALIZE FUNCTION
# -----------------------------
def normalize(text):
    if isinstance(text, str):
        text = text.lower()
        text = re.sub(r'[^a-z\s]', ' ', text)
        text = re.sub(r'\b(no|nos|of|date|etc)\b', ' ', text)
        text = " ".join(text.split())
        return text
    return ""

# -----------------------------
# MAPPING FUNCTION
# -----------------------------
def map_category(text):
    if not isinstance(text, str):
        return "Unknown"

    text = text.lower()

    if "criminal appeal" in text:
        return "Criminal Appeal"

    elif "civil appeal" in text:
        return "Civil Appeal"

    elif "writ petition" in text:
        return "Writ Petition"

    elif "transfer" in text:
        return "Transfer Case"

    elif "special leave petition" in text or "slp" in text:
        return "Special Leave Petition"

    elif "suo motu" in text or "suo moto" in text:
        return "Suo Motu Writ"

    else:
        return "Others"

# -----------------------------
# HOME
# -----------------------------
if menu == "Home":
    st.title("⚖ AI Legal Case Classification Dashboard")
    st.write("Upload dataset and analyze case categories automatically.")

# -----------------------------
# UPLOAD DATASET
# -----------------------------
elif menu == "Upload Dataset":

    st.title("📂 Upload Dataset")

    uploaded_file = st.file_uploader(
        "Upload Excel/CSV",
        type=["csv","xlsx","xls"]
    )

    if uploaded_file:

        try:
            df = pd.read_csv(uploaded_file)
        except:
            df = pd.read_excel(uploaded_file)

        st.dataframe(df.head())

        st.session_state["data"] = df.copy()

# -----------------------------
# DASHBOARD
# -----------------------------
elif menu == "Dashboard":

    st.title("📊 Case Analytics Dashboard")

    if "data" not in st.session_state:
        st.warning("Upload dataset first")
        st.stop()

    df = st.session_state["data"].copy()

    # -----------------------------
    # CLEANING
    # -----------------------------
    if "Case Category" not in df.columns:
        st.error("Column 'Case Category' not found ❌")
        st.stop()

    df["clean_category"] = df["Case Category"].fillna("").apply(normalize)
    df["Prediction"] = df["clean_category"].apply(map_category)

    # confidence (dummy)
    df["Confidence"] = df["Prediction"].apply(
        lambda x: 0.95 if x != "Others" else 0.6
    )

    # -----------------------------
    # FILTER
    # -----------------------------
    st.sidebar.subheader("🔍 Filters")

    selected = st.sidebar.multiselect(
        "Select Case Type",
        df["Prediction"].unique(),
        default=df["Prediction"].unique()
    )

    df_filtered = df[df["Prediction"].isin(selected)]

    # -----------------------------
    # METRICS
    # -----------------------------
    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Cases", len(df_filtered))
    col2.metric("Unique Types", df_filtered["Prediction"].nunique())
    col3.metric("Top Category", df_filtered["Prediction"].mode()[0])
    col4.metric("Least Category", df_filtered["Prediction"].value_counts().idxmin())

    # -----------------------------
    # INSIGHTS
    # -----------------------------
    st.subheader("📌 Insights")

    top_case = df_filtered["Prediction"].value_counts().idxmax()
    count = df_filtered["Prediction"].value_counts().max()

    st.success(f"🔥 Most common case: {top_case} ({count})")

    # -----------------------------
    # BAR CHART
    # -----------------------------
    st.subheader("📊 Case Distribution")

    fig_bar = px.bar(
        df_filtered["Prediction"].value_counts(),
        title="Case Distribution"
    )
    st.plotly_chart(fig_bar, use_container_width=True)

    # -----------------------------
    # PIE CHART
    # -----------------------------
    fig_pie = px.pie(
        values=df_filtered["Prediction"].value_counts().values,
        names=df_filtered["Prediction"].value_counts().index
    )
    st.plotly_chart(fig_pie, use_container_width=True)

    # -----------------------------
    # SEARCH
    # -----------------------------
    st.subheader("🔍 Search")

    search = st.text_input("Search Case Type")

    if search:
        result = df_filtered[
            df_filtered["Prediction"].str.lower().str.contains(search.lower())
        ]
        st.dataframe(result)

    # -----------------------------
    # DOWNLOAD
    # -----------------------------
    st.subheader("⬇ Download Report")

    st.download_button(
        "Download CSV",
        df_filtered.to_csv(index=False),
        "case_report.csv"
    )

# -----------------------------
# ABOUT
# -----------------------------
elif menu == "About":

    st.title("About")

    st.write("""
    Legal Case Classification Dashboard

    Features:
    - Python,
    - Pandas,
    - Numpy,
    - Visualization
    - Webscraping,
    - Nlp,
    - Streamlit.
    """)
