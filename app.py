import streamlit as st
import pandas as pd
import plotly.express as px

# =============================
# 1. Load Data
# =============================
st.set_page_config(page_title="Dashboard Service Request 2025", layout="wide")

@st.cache_data
def load_data():
    df = pd.read_csv('./Data SR 2025/SR 2025 - SR 2025.csv')
    df.columns = df.columns.str.strip().str.replace("\n", " ").str.replace(" ", "_")
    return df

df = load_data()

# =============================
# 2. Header
# =============================
st.title("📊 Dashboard Service Request 2025")

# =============================
# 3. KPI
# =============================
total_sr = len(df)
closed_sr = df[df["KET"].str.contains("Close", na=False)].shape[0]
avg_time = df["Lama_waktu_Pengerjaan_(_Jam_)"].mean()

# Inject CSS agar font metric jadi lebih besar
st.markdown(
    """
    <style>
    [data-testid="stMetricValue"] {
        font-size: 100px;   
        font-weight: bold;
        color: #2E86C1;    
    }
    [data-testid="stMetricLabel"] {
        font-size: 90px;   
    }
    </style>
    """,
    unsafe_allow_html=True
)

col1, col2, col3 = st.columns(3)
col1.metric("Total SR", total_sr)
col2.metric("SR Selesai (Close)", closed_sr)
col3.metric("Rata-rata Lama Pengerjaan (Jam)", f"{avg_time:.2f}")

st.markdown("---")

# =============================
# 4. Visualisasi
# =============================

col1, col2 = st.columns(2)
with col1:
    # SR per Bulan
    fig_month = px.histogram(df, x="BULAN", color="KET", title="Jumlah SR per Bulan")
    st.plotly_chart(fig_month, use_container_width=True)

with col2:
    # SR per Lini (Departemen)
    fig_dept = px.bar(df, x="Lini", color="KLASIFIKASI", title="SR per Lini")
    st.plotly_chart(fig_dept, use_container_width=True)

col1, col2 = st.columns(2)
with col1:
    # Distribusi Klasifikasi
    fig_class = px.pie(df, names="KLASIFIKASI", title="Distribusi Klasifikasi SR")
    st.plotly_chart(fig_class, use_container_width=True)

with col2:
    # Distribusi Klasifikasi
    df_klas = df['KLASIFIKASI'].value_counts().reset_index()
    df_klas.columns = ['Klasifikasi', 'Jumlah']
    fig_klasifikasi = px.bar(df_klas, x='Klasifikasi', y='Jumlah', title="Distribusi Klasifikasi", text='Jumlah')
    fig_klasifikasi.update_traces(textposition="outside")
    st.plotly_chart(fig_klasifikasi, use_container_width=True)

col1, col2 = st.columns(2)
with col1:
    # Top 10 Mesin Bermasalah
    top_mesin = df["NAMA_ALAT/MESIN/RUANGAN"].value_counts().head(10).reset_index()
    top_mesin.columns = ["Mesin", "Jumlah"]
    fig_mesin = px.bar(top_mesin, x="Mesin", y="Jumlah", title="Top 10 Mesin Bermasalah")
    st.plotly_chart(fig_mesin, use_container_width=True)

with col2:
    # Status SR tanpa data kosong
    df_status = df[df["STATUS_SR"].notna() & (df["STATUS_SR"].str.strip() != "#NUM!")]
    
    fig_status = px.pie(
        df_status,
        names="STATUS_SR",
        title="Status SR (Close vs Open)"
    )
    st.plotly_chart(fig_status, use_container_width=True)

col1, col2 = st.columns(2)
with col1:
    # Distribusi Lini
    df_lini = df['Lini'].value_counts().reset_index()
    df_lini.columns = ['Lini', 'Jumlah']
    fig_lini = px.bar(df_lini, x='Lini', y='Jumlah', title="Distribusi Lini", text='Jumlah')
    fig_lini.update_traces(textposition="outside")
    st.plotly_chart(fig_lini, use_container_width=True)

with col2:
    # Distribusi Bagian
    fig_bagian = px.pie(df, names='BAGIAN', title="Distribusi Bagian", hole=0.3)
    st.plotly_chart(fig_bagian, use_container_width=True)

col1, col2 = st.columns(2)
with col1:
    # Distribusi Penyebab
    df_penyebab = df['PENYEBAB'].value_counts().reset_index()
    df_penyebab.columns = ['Penyebab', 'Jumlah']
    fig_penyebab = px.bar(df_penyebab, x='Penyebab', y='Jumlah', title="Distribusi Penyebab", text='Jumlah')
    fig_penyebab.update_traces(textposition="outside")
    st.plotly_chart(fig_penyebab, use_container_width=True)

with col2:
    # Normalisasi kapitalisasi
    df["KATEGORI_PENYEBAB"] = df["KATEGORI_PENYEBAB"].str.strip().str.capitalize()

    # Distribusi Kategori Penyebab
    df_kat = df['KATEGORI_PENYEBAB'].value_counts().reset_index()
    df_kat.columns = ['Kategori Penyebab', 'Jumlah']
    
    fig_kat_penyebab = px.bar(
        df_kat,
        x='Kategori Penyebab',
        y='Jumlah',
        title="Distribusi Kategori Penyebab",
        text='Jumlah'
    )
    fig_kat_penyebab.update_traces(textposition="outside")
    st.plotly_chart(fig_kat_penyebab, use_container_width=True)