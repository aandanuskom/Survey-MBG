import streamlit as st
import pandas as pd
from db import tambah_data, ambil_data
import matplotlib.pyplot as plt

# ================= CONFIG =================
st.set_page_config(page_title="Dashboard Kepuasan", layout="wide")

# ================= CSS =================
st.markdown("""
<style>

/* Background */
[data-testid="stAppViewContainer"] {
    background: linear-gradient(135deg, #eef2f7, #ffffff);
}

/* Card utama */
.block-container {
    background-color: white;
    padding: 2rem;
    border-radius: 15px;
    box-shadow: 0px 4px 20px rgba(0,0,0,0.05);
}

/* Judul */
h1, h2, h3 {
    color: #2c3e50;
}

/* Tombol */
.stButton>button {
    background: linear-gradient(135deg, #4facfe, #00c6ff);
    color: white;
    border-radius: 10px;
    border: none;
    height: 40px;
}

/* Input */
input, textarea, select {
    border-radius: 8px !important;
}

/* Table */
[data-testid="stDataFrame"] {
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)

# ================= SENTIMEN =================
def analisis_sentimen(teks):
    teks = teks.lower()

    positif = [
        "bagus", "puas", "mantap", "baik", "memuaskan", "membantu",
        "keren", "hebat", "luar biasa", "top", "recommended", "rekomendasi",
        "cepat", "ramah", "suka", "senang", "nyaman", "worth it",
        "berguna", "bermanfaat", "efektif", "efisien",
        "jos", "sip", "oke", "ok", "mantul", "best", "favorit",
        "cocok", "pas", "akurat", "terbaik", "good", "great",
        "luarbiasa", "maksimal", "memadai", "solid",
        # slang / daerah
        "mantap jiwa", "cakep", "asik", "enak", "nyuss",
        "tokcer", "jos gandos", "maknyus", "dahsyat"
    ]

    negatif = [
        "buruk", "jelek", "tidak puas", "kecewa", "parah",
        "kurang",
        "lambat", "lelet", "lemot", "error", "rusak",
        "ribet", "susah", "bingung", "tidak membantu",
        "gak membantu", "tidak jelas", "zonk",
        "jelek banget", "buruk sekali", "parah banget",
        "mengecewakan", "gagal", "tidak berfungsi",
        "payah", "kacau", "berantakan", "amburadul",
        "tidak layak", "tidak sesuai", "tidak efektif",
        "tidak efisien", "bikin kesel", "kesal",
        "bete", "capek", "buang waktu",
        # slang / daerah
        "anjir jelek", "gaje", "ngaco", "absurd",
        "kagak bagus", "gak jelas", "ndak bagus",
        "dak bagus", "teu hade", "henteu bagus",
        "ndak memuaskan", "gak memuaskan"
    ]

    # PRIORITAS NEGATIF (biar "tidak bagus" gak salah jadi positif)
    if any(k in teks for k in negatif):
        return "Tidak Puas"
    elif any(k in teks for k in positif):
        return "Puas"
    else:
        return "Netral"

# ================= HEADER =================
st.title("📊 Sistem Analisis Kepuasan Siswa")

# ================= LAYOUT =================
col_kiri, col_kanan = st.columns([1, 2])

# =========================================================
# 📝 KIRI = FORM INPUT
# =========================================================
with col_kiri:
    st.subheader("📝 Input Komentar")

    with st.form("form_input", clear_on_submit=True):
        nama = st.text_input("Nama")
        sekolah = st.text_input("Sekolah")
        kelas = st.selectbox("Kelas", ["X", "XI", "XII"])
        komentar = st.text_area("Komentar")

        submit = st.form_submit_button("Kirim")

        if submit:
            if nama and sekolah and komentar:
                sentimen = analisis_sentimen(komentar)
                tambah_data(nama, sekolah, kelas, komentar, sentimen)

                st.success(f"✅ Data tersimpan ({sentimen})")

                st.rerun()
            else:
                st.warning("⚠️ Isi semua field!")

# =========================================================
# 📊 KANAN = DASHBOARD + TABEL + GRAFIK
# =========================================================
with col_kanan:
    st.subheader("📊 Dashboard")

    data = ambil_data()

    if data:
        df = pd.DataFrame(data, columns=[
            "ID", "Nama", "Sekolah", "Kelas", "Komentar", "Hasil (Sentimen)", "Tanggal"
        ]).drop(columns=["ID"])

        # ===== FILTER =====
        df["Sekolah"] = df["Sekolah"].astype(str).str.strip()

        sekolah_list = sorted(df["Sekolah"].unique())

        # default index = 0 → "Semua"
        pilih = st.selectbox(
            "Filter Sekolah",
            ["Semua"] + sekolah_list,
            index=0
        )

        # LOGIC UTAMA
        if pilih == "Semua":
            df_filter = df
        else:
            df_filter = df[df["Sekolah"] == pilih]

        # ===== TABEL =====
        st.dataframe(df_filter, use_container_width=True)

        # ===== STATISTIK =====
        st.subheader("📊 Statistik Sentimen")

        sentimen_counts = df_filter["Hasil (Sentimen)"].value_counts()

        warna = {
            "Puas": "#2ecc71",
            "Tidak Puas": "#e74c3c",
            "Netral": "#95a5a6"
        }

        colors = [warna.get(x, "#3498db") for x in sentimen_counts.index]

        col1, col2, col3 = st.columns(3)

        # ===== BAR =====
        with col1:
            fig1, ax1 = plt.subplots(figsize=(4,3))
            ax1.bar(sentimen_counts.index, sentimen_counts.values, color=colors)
            ax1.set_title("Bar Chart")
            st.pyplot(fig1)

        # ===== PIE =====
        with col2:
            fig2, ax2 = plt.subplots(figsize=(4,3))
            ax2.pie(
                sentimen_counts,
                labels=sentimen_counts.index,
                autopct='%1.1f%%',
                colors=colors
            )
            ax2.set_title("Pie Chart")
            st.pyplot(fig2)

        # ===== METRIC =====
        with col3:
            total = sentimen_counts.sum()
            st.metric("Total Responden", total)

            st.write("### Ringkasan")
            for k, v in sentimen_counts.items():
                st.write(f"{k}: {v}")

    else:
        st.info("Belum ada data")