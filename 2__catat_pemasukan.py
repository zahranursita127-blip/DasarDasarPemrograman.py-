import streamlit as st
from datetime import date

st.set_page_config(page_title="Catat Pemasukan", page_icon="📥")

# Pastikan session_state tetap ada jika halaman dibuka langsung
if "transaksi" not in st.session_state:
    st.session_state["transaksi"] = []
if "daftar_anggota" not in st.session_state:
    st.session_state["daftar_anggota"] = ["Nico", "Doni", "Zaki", "Zahra", "Boboiboy topan"]

st.title("📥 Catat Pemasukan Kas")
st.write("Gunakan form di bawah ini untuk mencatat iuran anggota atau sumber dana masuk lainnya.")

# FORM INPUT PEMASUKAN
with st.form("form_pemasukan", clear_on_submit=True):
    tanggal = st.date_input("Tanggal Transaksi", value=date.today())
    kategori = st.selectbox("Kategori Pemasukan", ["Iuran Kas Rutin", "Denda", "Donasi", "Dana Usaha"])
    
    # Pilihan nama anggota atau sumber dana manual
    nama = st.selectbox("Pilih Nama Anggota (Jika Iuran)", st.session_state["daftar_anggota"] + ["Lainnya / Non-Anggota"])
    sumber_lain = st.text_input("Atau ketik nama/sumber dana manual (opsional)")
    
    nominal = st.number_input("Nominal Pemasukan (Rp)", min_value=1000, step=1000, value=10000)
    keterangan = st.text_input("Keterangan (contoh: Kas Minggu ke-1)")
    
    submit = st.form_submit_button("Simpan Pemasukan")

    if submit:
        # Menentukan nama penyetor yang dipakai
        penyetor = sumber_lain if sumber_lain.strip() != "" else nama
        
        # Membuat dictionary data baru
        data_baru = {
            "tanggal": str(tanggal),
            "jenis": "Pemasukan",
            "kategori": kategori,
            "nama_ket": f"{penyetor} - {keterangan}",
            "nominal": nominal
        }
        
        # Menyimpan ke dalam list session_state
        st.session_state["transaksi"].append(data_baru)
        st.success(f"Berhasil mencatat pemasukan sebesar Rp {nominal:,.0f} dari {penyetor}!")

st.divider()

# FITUR CEK STATUS IURAN ANGGOTA
st.subheader("📋 Status Pembayaran Kas Anggota")

# Mencari siapa saja yang sudah pernah bayar 'Iuran Kas Rutin'
sudah_bayar = []
for item in st.session_state["transaksi"]:
    if item["jenis"] == "Pemasukan" and item["kategori"] == "Iuran Kas Rutin":
        for anggota in st.session_state["daftar_anggota"]:
            if anggota in item["nama_ket"] and anggota not in sudah_bayar:
                sudah_bayar.append(anggota)

col1, col2 = st.columns(2)
with col1:
    st.write("**✅ Sudah Bayar:**")
    if len(sudah_bayar) == 0:
        st.write("- Belum ada -")
    for orang in sudah_bayar:
        st.write(f"- {orang}")

with col2:
    st.write("**❌ Belum Bayar:**")
    for orang in st.session_state["daftar_anggota"]:
        if orang not in sudah_bayar:
            st.write(f"- {orang}")