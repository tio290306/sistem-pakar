import streamlit as st

st.title("Sistem Pakar Penentuan Diskon Pelanggan")

# Input pengguna
jumlah_kunjungan = st.number_input("Jumlah kunjungan pelanggan:", min_value=0, step=1)
total_spent = st.number_input("Total belanja pelanggan (Rp):", min_value=0, step=1000)

# RULE SISTEM PAKAR
def hitung_diskon(kunjungan, spent):
    if kunjungan >= 10 and spent >= 2000000:
        return "Diskon 25%"
    elif kunjungan >= 7 and spent >= 1500000:
        return "Diskon 20%"
    elif kunjungan >= 5 and spent >= 1000000:
        return "Diskon 15%"
    elif kunjungan >= 3 and spent >= 500000:
        return "Diskon 10%"
    else:
        return "Diskon 5%"

# Tombol proses
if st.button("Hitung Diskon"):
    hasil = hitung_diskon(jumlah_kunjungan, total_spent)
    st.success(f"Diskon yang didapatkan pelanggan: {hasil}")
