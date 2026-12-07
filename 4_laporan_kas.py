import streamlit as st
import csv
import io

st.set_page_config(page_title="Laporan Kas", page_icon="📑", layout="wide")

if "transaksi" not in st.session_state:
    st.session_state["transaksi"] = []

st.title("📑 Laporan & Riwayat Mutasi Kas")

data_semua = st.session_state["transaksi"]

if len(data_semua) == 0:
    st.info("Belum ada data transaksi untuk ditampilkan. Silakan input di halaman Pemasukan atau Pengeluaran.")
else:
    # 1. BAGIAN FILTER DATA
    st.subheader("🔍 Filter Riwayat Transaksi")
    col1, col2 = st.columns(2)
    
    with col1:
        filter_jenis = st.selectbox("Filter Jenis Transaksi", ["Semua", "Pemasukan", "Pengeluaran"])
    with col2:
        # Mengambil daftar kategori unik yang ada di data
        semua_kategori = ["Semua"] + list(set(item["kategori"] for item in data_semua))
        filter_kategori = st.selectbox("Filter Kategori", semua_kategori)

    # Proses penyaringan data menggunakan perulangan & percabangan
    hasil_filter = []
    for item in data_semua:
        cocok_jenis = (filter_jenis == "Semua") or (item["jenis"] == filter_jenis)
        cocok_kategori = (filter_kategori == "Semua") or (item["kategori"] == filter_kategori)
        
        if cocok_jenis and cocok_kategori:
            hasil_filter.append(item)

    # Menampilkan tabel hasil filter
    st.dataframe(hasil_filter, use_container_width=True)

    st.divider()

    # 2. REKAP PENGELUARAN PER KATEGORI
    st.subheader("📊 Rekap Pengeluaran per Kategori")
    rekap_kategori = {}
    for item in data_semua:
        if item["jenis"] == "Pengeluaran":
            kat = item["kategori"]
            if kat in rekap_kategori:
                rekap_kategori[kat] += item["nominal"]
            else:
                rekap_kategori[kat] = item["nominal"]

    if len(rekap_kategori) == 0:
        st.write("Belum ada data pengeluaran.")
    else:
        for kat, total in rekap_kategori.items():
            st.write(f"- **{kat}**: Rp {total:,.0f}".replace(",", "."))

    st.divider()

    # 3. FITUR DOWNLOAD CSV & RESET DATA
    col_dl, col_reset = st.columns(2)

    with col_dl:
        # Mengubah list of dictionary menjadi file CSV di memori menggunakan modul bawaan 'csv'
        output = io.StringIO()
        writer = csv.DictWriter(output, fieldnames=["tanggal", "jenis", "kategori", "nama_ket", "nominal"])
        writer.writeheader()
        writer.writerows(hasil_filter)
        csv_data = output.getvalue()

        st.download_button(
            label="📥 Unduh Laporan (CSV / Excel)",
            data=csv_data,
            file_name="laporan_uang_kas.csv",
            mime="text/csv"
        )

    with col_reset:
        if st.button("🗑️ Hapus Semua Data Kas", type="primary"):
            st.session_state["transaksi"] = []
            st.warning("Semua data transaksi telah dikosongkan!")
            st.rerun()