import streamlit as st

# --- Fungsi untuk menghitung luas persegi ---
def luas_persegi(sisi):
    """Menghitung luas persegi."""
    # Pastikan sisi adalah angka positif sebelum perhitungan
    if sisi > 0:
        luas = sisi * sisi
        return luas
    else:
        # Kembalikan None atau raise error jika sisi tidak valid
        return None

# --- Antarmuka Pengguna Streamlit ---

st.title("📐 Penghitung Luas Persegi Sederhana")

# Input dari pengguna
sisi = st.number_input(
    label="Masukkan panjang sisi persegi:",
    min_value=0.0,
    value=1.0,  # Nilai default
    step=0.1,
    format="%.2f"
)

# Tombol untuk memicu perhitungan
if st.button("Hitung Luas"):
    if sisi is not None and sisi > 0:
        hasil_luas = luas_persegi(sisi)
        # Menampilkan hasil
        st.success(f"Luas persegi dengan sisi **{sisi:.2f}** adalah **{hasil_luas:.2f}**.")
    elif sisi is not None and sisi == 0:
        st.warning("Panjang sisi harus lebih besar dari 0.")
    else:
        st.error("Input sisi tidak valid.")