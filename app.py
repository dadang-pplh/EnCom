import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Self Assessment Kepatuhan LH", page_icon="🌿", layout="wide")

@st.cache_data
def load_data():
    return pd.read_csv("data_kewajiban.csv")

data = load_data()

st.title("🌿 Self Assessment Kepatuhan Lingkungan Hidup")
st.markdown("""Aplikasi ini membantu pelaku usaha menilai tingkat kepatuhan terhadap **kewajiban perlindungan dan pengelolaan lingkungan hidup**.
Silakan isi sesuai kondisi sebenarnya untuk mendapatkan hasil evaluasi otomatis.""")

st.divider()

st.header("1️⃣ Identitas Usaha")
nama = st.text_input("Nama Usaha")
penanggung_jawab = st.text_input("Nama Penanggung Jawab")
jenis_usaha = st.selectbox("Jenis Usaha", ["Industri", "Perdagangan", "Pertanian", "Jasa", "Lainnya"])
skala = st.radio("Skala Usaha", ["Mikro", "Kecil", "Menengah", "Besar"])
lokasi = st.text_input("Lokasi Usaha (Kabupaten/Kota)")

st.divider()

st.header("2️⃣ Kuesioner Kepatuhan")
st.markdown("Jawab setiap pertanyaan berikut dengan **Ya** atau **Tidak** sesuai kondisi usaha Anda.")

responses = []
for i, row in data.iterrows():
    jawab = st.radio(f"{i+1}. {row['Kewajiban']}", ["Ya", "Tidak"], index=1, key=f"q_{i}")
    responses.append(1 if jawab == "Ya" else 0)

total = len(responses)
score = sum(responses) / total * 100
status = "Taat" if score >= 80 else "Cukup Taat" if score >= 50 else "Tidak Taat"

st.divider()
st.header("3️⃣ Hasil Penilaian")

col1, col2, col3 = st.columns(3)
col1.metric("Total Pertanyaan", total)
col2.metric("Skor Kepatuhan", f"{score:.1f}%")
col3.metric("Status Kepatuhan", status)

if status == "Taat":
    st.success("✅ Selamat! Usaha Anda tergolong **TAAT** terhadap kewajiban lingkungan hidup.")
elif status == "Cukup Taat":
    st.warning("⚠️ Usaha Anda **CUKUP TAAT**, namun masih ada kewajiban yang perlu dipenuhi.")
else:
    st.error("🚨 Usaha Anda **BELUM TAAT**. Segera penuhi kewajiban lingkungan sesuai rekomendasi di bawah.")

fig, ax = plt.subplots()
ax.pie([sum(responses), total - sum(responses)], labels=["Ya (Dipenuhi)", "Tidak (Belum)"], autopct="%1.0f%%", startangle=90)
ax.set_title("Distribusi Kepatuhan")
st.pyplot(fig)

st.subheader("📋 Kewajiban yang Belum Dipenuhi")
belum = data.loc[[r == 0 for r in responses]]

if belum.empty:
    st.success("Semua kewajiban telah dipenuhi. Pertahankan dan tingkatkan praktik pengelolaan lingkungan Anda! 🌱")
else:
    st.warning("Berikut kewajiban yang belum dipenuhi beserta dasar hukum dan rekomendasinya:")
    st.dataframe(belum[["Kewajiban", "Dasar_Hukum", "Rekomendasi"]], use_container_width=True)

st.divider()
st.markdown("""**Catatan:**  
Penilaian ini bersifat _self assessment_. Untuk validasi dan tindak lanjut, harap berkoordinasi dengan Dinas Lingkungan Hidup setempat.  
© 2025 Dinas Lingkungan Hidup Kabupaten Sukoharjo (Konsep oleh Anda)""")
