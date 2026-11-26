
import streamlit as st

st.set_page_config(
    page_title="Kalkulator Kasir",
    page_icon="🛒"
)

st.title("🛒 KALKULATOR KASIR PINTAR")
st.write("Aplikasi untuk menghitung total belanja dan diskon.")

st.divider()

# Fungsi untuk menghitung belanja
def hitung_belanja(harga, jumlah, diskon):
    subtotal = harga * jumlah
    potongan = subtotal * diskon / 100
    total = subtotal - potongan
    return subtotal, potongan, total

# Widget input 1
nama_barang = st.text_input("Nama Barang")

# Widget input 2
harga = st.number_input(
    "Harga Barang (Rp)",
    min_value=0,
    value=10000,
    step=1000
)

# Widget input 3
jumlah = st.number_input(
    "Jumlah Barang",
    min_value=1,
    value=1,
    step=1
)

# Widget input 4
diskon = st.slider(
    "Pilih Diskon (%)",
    min_value=0,
    max_value=50,
    value=10
)

st.divider()

if st.button("HITUNG TOTAL BELANJA"):

    if nama_barang == "":
        st.warning("Masukkan nama barang terlebih dahulu.")

    elif harga <= 0:
        st.warning("Harga barang harus lebih dari 0.")

    else:
        subtotal, potongan, total = hitung_belanja(
            harga, jumlah, diskon
        )

        if diskon >= 30:
            kategori = "Diskon Besar"
        elif diskon >= 10:
            kategori = "Diskon Sedang"
        else:
            kategori = "Diskon Kecil"

        st.success("Perhitungan berhasil!")

        st.subheader("Detail Belanja")
        st.write("Nama Barang:", nama_barang)
        st.write("Harga Satuan: Rp", f"{harga:,.0f}")
        st.write("Jumlah Barang:", jumlah)
        st.write("Kategori:", kategori)

        st.divider()

        st.write("Subtotal: Rp", f"{subtotal:,.0f}")
        st.write("Potongan Diskon: Rp", f"{potongan:,.0f}")

        st.metric(
            "TOTAL PEMBAYARAN",
            f"Rp {total:,.0f}",
            delta=f"Hemat Rp {potongan:,.0f}"
        )
