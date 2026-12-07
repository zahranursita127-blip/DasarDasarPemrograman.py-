import streamlit as st
from datetime import date

st.set_page_config(page_title="Catat Pengeluaran", page_icon="📤")

if "transaksi" not in st.session_state:
    st.session_state["transaksi"] = []

# Fungsi lokal untuk mengecek sisa saldo saat ini
def cek_saldo_sekarang():
    masuk = sum(x["nominal"] for x in st.session_state["transaksi"] if x["jenis"] == "Pemasukan")
    keluar = sum(x["nominal"] for x in st.session_state["transaksi"] if x["jenis"] == "Pengeluaran")
    return masuk - keluar

st.title("📤 Catat Pengeluaran Kas")

saldo_saat_ini = cek_saldo_sekarang()
st.info(f"💳 **Sisa Saldo Kas Tersedia:** Rp {saldo_saat_ini:,.0f}".replace(",", "."))

# FORM INPUT PENGELUARAN
with st.form("form_pengeluaran", clear_on_submit=True):
    tanggal = st.date_input("Tanggal Pengeluaran", value=date.today())
    keperluan = st.text_input("Keperluan / Nama Barang (contoh: Fotokopi Soal)")
    kategori = st.selectbox("Kategori Pengeluaran", ["ATK & Perlengkapan", "Konsumsi", "Acara/Kegiatan", "Operasional"])
    nominal = st.number_input("Nominal Pengeluaran (Rp)", min_value=500, step=500, value=5000)
    pj = st.text_input("Penanggung Jawab")
    
    submit = st.form_submit_button("Simpan Pengeluaran")

    if submit:
        # Validasi 1: Input teks tidak boleh kosong
        if keperluan.strip() == "" or pj.strip() == "":
            st.warning("⚠️ Mohon isi nama keperluan dan penanggung jawab!")
        # Validasi 2: Pengeluaran tidak boleh melebihi sisa saldo
        elif nominal > saldo_saat_ini:
            st.error(f"❌ Transaksi ditolak! Nominal (Rp {nominal:,.0f}) melebihi sisa saldo kas (Rp {saldo_saat_ini:,.0f}).")
        else:
            data_baru = {
                "tanggal": str(tanggal),
                "jenis": "Pengeluaran",
                "kategori": kategori,
                "nama_ket": f"{keperluan} (PJ: {pj})",
                "nominal": nominal
            }
            st.session_state["transaksi"].append(data_baru)
            st.success(f"Pengeluaran untuk '{keperluan}' sebesar Rp {nominal:,.0f} berhasil dicatat!")
            st.rerun() # Refresh halaman agar info sisa saldo di atas langsung ter-update