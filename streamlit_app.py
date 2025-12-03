import streamlit as st
import pandas as pd
import plotly.express as px
from sklearn import datasets
import io

st.set_page_config(page_title="Data Explorer Streamlit App", layout="wide")

st.title("📊 Data Explorer — siap deploy ke Streamlit via GitHub")
st.write("Aplikasi kecil untuk eksplorasi data: upload CSV atau gunakan dataset contoh (Iris). Visualisasi interaktif memakai Plotly.")

# Sidebar
st.sidebar.header("Pilihan Data")
use_sample = st.sidebar.selectbox("Pilih dataset contoh atau upload CSV:", ("Iris (sample)", "Upload CSV"))

uploaded_file = None
if use_sample == "Upload CSV":
    uploaded_file = st.sidebar.file_uploader("Upload file CSV", type=["csv"]) 

# Option: pilih kolom x/y untuk scatter
st.sidebar.header("Visualisasi")
chart_type = st.sidebar.selectbox("Tipe grafik", ("Scatter", "Histogram", "Boxplot", "Line (group mean)"))

# Helper: load data
@st.cache_data
def load_iris():
    iris = datasets.load_iris()
    df = pd.DataFrame(iris.data, columns=iris.feature_names)
    # Normalize column names to be friendly
    df.columns = [c.replace(" (cm)", "").replace(" ", "_") for c in df.columns]
    df["target"] = pd.Categorical([iris.target_names[i] for i in iris.target])
    return df

@st.cache_data
def read_csv(bytes_io):
    return pd.read_csv(bytes_io)

# Load chosen dataset
if use_sample == "Iris (sample)":
    df = load_iris()
else:
    if uploaded_file is not None:
        try:
            df = read_csv(uploaded_file)
        except Exception as e:
            st.error(f"Gagal membaca CSV: {e}")
            st.stop()
    else:
        st.info("Silakan upload CSV di sidebar atau pilih Iris sample.")
        st.stop()

st.subheader("Preview Data")
with st.expander("Tampilkan 10 baris pertama"):
    st.dataframe(df.head(10))

numeric_columns = df.select_dtypes(include=["number"]).columns.tolist()
all_columns = df.columns.tolist()

if len(numeric_columns) == 0:
    st.error("Tidak ada kolom numerik di dataset — grafik numerik tidak tersedia.")
else:
    # Visual options
    if chart_type == "Scatter":
        x_col = st.sidebar.selectbox("X axis", numeric_columns, index=0)
        y_col = st.sidebar.selectbox("Y axis", numeric_columns, index=min(1, len(numeric_columns)-1))
        color_col = None
        # If there's a categorical column, let user pick color
        cat_cols = df.select_dtypes(include=["object", "category"]).columns.tolist()
        if cat_cols:
            color_col = st.sidebar.selectbox("Color (categorical)", [None] + cat_cols, index=0)

        fig = px.scatter(df, x=x_col, y=y_col, color=color_col, title=f"Scatter: {x_col} vs {y_col}")
        fig.update_layout(autosize=True)
        st.plotly_chart(fig, use_container_width=True)

    elif chart_type == "Histogram":
        hist_col = st.sidebar.selectbox("Pilih kolom numerik", numeric_columns)
        bins = st.sidebar.slider("Bins", min_value=5, max_value=100, value=20)
        fig = px.histogram(df, x=hist_col, nbins=bins, title=f"Histogram: {hist_col}")
        st.plotly_chart(fig, use_container_width=True)

    elif chart_type == "Boxplot":
        box_col = st.sidebar.selectbox("Pilih kolom numerik (value)", numeric_columns)
        group_col = st.sidebar.selectbox("Group by (opsional, kategori)", [None] + all_columns, index=0)
        if group_col is None:
            fig = px.box(df, y=box_col, title=f"Boxplot: {box_col}")
        else:
            fig = px.box(df, x=group_col, y=box_col, title=f"Boxplot: {box_col} grouped by {group_col}")
        st.plotly_chart(fig, use_container_width=True)

    elif chart_type == "Line (group mean)":
        # line chart showing mean of numeric columns grouped by a chosen categorical column
        group_col = st.sidebar.selectbox("Group by (kategori)", [None] + all_columns, index=0)
        if group_col is None or group_col not in df.columns:
            st.warning("Pilih kolom kategori untuk menghitung mean per grup (mis. species/target)")
        else:
            means = df.groupby(group_col)[numeric_columns].mean().reset_index()
            # melt for line plotting
            melted = means.melt(id_vars=[group_col], value_vars=numeric_columns, var_name="feature", value_name="mean")
            fig = px.line(melted, x="feature", y="mean", color=group_col, markers=True, title=f"Mean per fitur grouped by {group_col}")
            st.plotly_chart(fig, use_container_width=True)

# Simple stats
st.subheader("Statistic Ringkas")
with st.expander("Tampilkan statistik deskriptif"):
    st.write(df.describe(include='all'))

# Download button for current dataframe
csv = df.to_csv(index=False).encode('utf-8')
st.download_button(label="Download dataset (CSV)", data=csv, file_name="data_export.csv", mime='text/csv')

# Footer / tips
st.markdown("---")
st.markdown("**Tips deploy ke Streamlit Community Cloud / Streamlit Sharing:** upload file ini (`streamlit_app.py`) ke repository GitHub (root), tambahkan `requirements.txt`, lalu buka https://share.streamlit.io dan pilih repository Anda.")

# Example: add small sample of how to save current plot as static image (optional)
st.info("Aplikasi ini menggunakan Plotly untuk grafik interaktif. Untuk grafik statis, Anda bisa eksternalize dengan `fig.to_image()` jika menginstal kaleido.")

# End of app
