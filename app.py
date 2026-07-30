import streamlit as st

# Tetapan Halaman
st.set_page_config(page_title="Profil Saya & Kalkulator BMI", page_icon="👤", layout="wide")

# ---------------------------------------------------------
# 3. KEMASAN & SUSUN ATUR (Sidebar)
# ---------------------------------------------------------
st.sidebar.title("Menu Utama")
st.sidebar.info("Aplikasi Web Streamlit - DFK50083 Aktiviti MK05")

# ---------------------------------------------------------
# 1. BAHAGIAN PROFIL (ASAS)
# ---------------------------------------------------------
# Tajuk utama (Title) dan Sub-tajuk (Header)
st.title("👋 Selamat Datang ke Aplikasi Profil Saya")
st.subheader("Pembangunan Aplikasi Web Ringkas Menggunakan Streamlit")

# Susun Atur Menggunakan Kolom (st.columns)
col_gambar, col_maklumat = st.columns([1, 2])

with col_gambar:
    # Elemen Visual: Gambar Profil
    st.image("profile.jpeg", caption="Gambar Profil Saya", use_container_width=True)

with col_maklumat:
    st.markdown("""
    ### 👨‍💻 Maklumat Diri
    * **Nama:** MUHAMMAD SYAHMI HAKIM BIN ZAMBRY
    * **Bidang Pengajian:** Teknologi Maklumat 
    * **Hobi:** Melayan Filem,Membaca Isu Semasa
    """)

st.markdown("---")

# ---------------------------------------------------------
# 2. BAHAGIAN INTERAKTIF (WIDGETS & LOGIK)
# ---------------------------------------------------------
st.header("Kalkulator BMI Interaktif")
st.write("Sila masukkan maklumat anda di bawah untuk mengira Indeks Jisim Badan (BMI):")

# Penggunaan 2 Elemen Input dalam Kolom
col_input1, col_input2 = st.columns(2)

with col_input1:
    # Input 1: Berat Badan (st.number_input)
    berat = st.number_input("Masukkan Berat Badan (kg):", min_value=1.0, max_value=200.0, value=65.0, step=0.5)

with col_input2:
    # Input 2: Tinggi (st.slider)
    tinggi_cm = st.slider("Pilih Tinggi Badan (cm):", min_value=100, max_value=220, value=170)

# Butang untuk menjalankan logik (st.button)
if st.button("Kira BMI"):
    tinggi_m = tinggi_cm / 100
    bmi = berat / (tinggi_m ** 2)

    st.subheader(f"Keputusan BMI Anda: **{bmi:.2f}**")

    # Logik Respon / Output Berdasarkan Input Pengguna
    if bmi < 18.5:
        st.warning("Kategori: Kurang Berat Badan (Underweight)")
    elif 18.5 <= bmi < 24.9:
        st.success("Kategori: Berat Badan Normal (Normal)")
    elif 25.0 <= bmi < 29.9:
        st.info("Kategori: Berlebihan Berat Badan (Overweight)")
    else:
        st.error("Kategori: Obesiti (Obese)")