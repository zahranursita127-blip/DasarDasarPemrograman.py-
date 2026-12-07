import streamlit as st

# Konfigurasi judul tab browser
st.set_page_config(page_title="Aplikasi Uang Kas", page_icon="💰", layout="wide")

# 1. INISIALISASI SESSION STATE (Penyimpanan data sementara antar halaman)
if "transaksi" not in st.session_state:
    st.session_state["transaksi"] = []

if "daftar_anggota" not in st.session_state:
    st.session_state["daftar_anggota"] = ["Nico", "Doni", "Zaki", "Zahra", "boboiboy topan"]

# 2. FUNGSI-FUNGSI BANTUAN (Konsep Modular / def)
def format_rupiah(angka):
    return f"Rp {angka:,.0f}".replace(",", ".")

def hitung_keuangan():
    total_masuk = 0
    total_keluar = 0
    # Perulangan untuk menjumlahkan setiap transaksi
    for item in st.session_state["transaksi"]:
        if item["jenis"] == "Pemasukan":
            total_masuk += item["nominal"]
        elif item["jenis"] == "Pengeluaran":
            total_keluar += item["nominal"]
    saldo = total_masuk - total_keluar
    return total_masuk, total_keluar, saldo

# 3. TAMPILAN UTAMA HALAMAN 1
st.title("💰 Dashboard & Rekap Saldo Kas")
st.write("Selamat datang di sistem pencatatan uang kas kelas/organisasi.")
st.divider()

# Memanggil fungsi perhitungan
masuk, keluar, saldo = hitung_keuangan()

# Menampilkan 3 Kartu Metrik berdampingan
col1, col2, col3 = st.columns(3)
col1.metric("Total Pemasukan", format_rupiah(masuk))
col2.metric("Total Pengeluaran", format_rupiah(keluar))
col3.metric("Sisa Saldo Akhir", format_rupiah(saldo))

# Logika Percabangan (if-else) untuk peringatan status kas
if saldo < 50000:
    st.error("⚠️ Peringatan: Sisa saldo menipis (kurang dari Rp 50.000). Segera lakukan penagihan kas!")
else:
    st.success("✅ Status Kas: Saldo dalam kondisi aman.")

st.divider()

# Menampilkan Grafik & 5 Transaksi Terakhir
kiri, kanan = st.columns(2)

with kiri:
    st.subheader("📊 Perbandingan Masuk vs Keluar")
    data_grafik = {
        "Pemasukan": masuk,
        "Pengeluaran": keluar
    }
    st.dataframe(data_grafik, use_container_width=True)

with kanan:
    st.subheader("🕒 5 Transaksi Terakhir")
    if len(st.session_state["transaksi"]) == 0:
        st.info("Belum ada data transaksi yang dicatat.")
    else:
        # Mengambil 5 data terakhir dan membalik urutannya (terbaru di atas)
        lima_terakhir = st.session_state["transaksi"][-5:][::-1]
        st.table(lima_terakhir)