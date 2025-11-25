import streamlit as st

# --- Judul dan Pengaturan Halaman ---
st.set_page_config(
    page_title="Virtual Lab Aritmatika Sosial Interaktif",
    layout="wide"
)

st.title("💰 Virtual Lab Aritmatika Sosial")
st.write("Eksplorasi Untung-Rugi, Diskon, Bruto-Netto-Tara, Pajak, dan Bunga.")

# --- SIDEBAR: Pilihan Topik ---
st.sidebar.header("⚙️ Pilih Topik")
topik_pilihan = st.sidebar.radio(
    "Pilih Modul Pembelajaran:",
    ["1. Untung & Rugi", "2. Diskon & Pajak", "3. Bruto, Netto, & Tara", "4. Bunga (Tunggal)"]
)

# --- FUNGSI FORMATTING ---
def format_rp(angka):
    """Memformat angka menjadi string mata uang Rupiah."""
    return f"Rp {angka:,.0f}".replace(",", "_").replace(".", ",").replace("_", ".")

# --- CONTAINER UTAMA ---
st.header(f"## {topik_pilihan}")

# ====================================================================
# MODUL 1: UNTUNG & RUGI
# ====================================================================
if topik_pilihan == "1. Untung & Rugi":
    
    st.subheader("Simulasi Jual Beli")
    
    # Input Interaktif
    harga_beli = st.slider("Harga Beli (Modal):", 100_000, 10_000_000, 500_000, 10_000)
    persentase_perubahan = st.slider("Target Persentase Untung/Rugi (%):", -50, 50, 10, 1)
    
    # Perhitungan
    harga_jual = harga_beli * (1 + persentase_perubahan / 100)
    keuntungan_kerugian = harga_jual - harga_beli
    
    # Hasil
    col1, col2 = st.columns(2)
    
    with col1:
        st.metric(label="Harga Beli", value=format_rp(harga_beli))
        st.metric(label="Persentase Target", value=f"{persentase_perubahan}%")
        st.metric(label="Harga Jual Akhir", value=format_rp(harga_jual))
        
    with col2:
        st.metric(label="Keuntungan / Kerugian", 
                  value=format_rp(keuntungan_kerugian), 
                  delta=f"{persentase_perubahan}% dari Harga Beli")
        
        if keuntungan_kerugian > 0:
            st.success("🎉 **STATUS: UNTUNG**")
        elif keuntungan_kerugian < 0:
            st.error("📉 **STATUS: RUGI**")
        else:
            st.info("⚖️ **STATUS: IMPAS**")
            
    st.markdown("---")
    st.subheader("💡 Rumus Kunci")
    st.latex(r"Harga\ Jual = Harga\ Beli \times \left(1 + \frac{\text{Persentase Untung/Rugi}}{100}\right)")
    st.latex(r"\text{Untung/Rugi} = \text{Harga Jual} - \text{Harga Beli}")

# ====================================================================
# MODUL 2: DISKON & PAJAK
# ====================================================================
elif topik_pilihan == "2. Diskon & Pajak":
    
    st.subheader("Simulasi Pembelian Barang")
    
    # Input Interaktif
    harga_dasar = st.slider("Harga Awal Barang:", 100_000, 5_000_000, 1_000_000, 10_000)
    persen_diskon = st.slider("Persentase Diskon (%):", 0, 50, 10, 1)
    persen_pajak = st.slider("Persentase Pajak (PPN/PPN) (%):", 0, 20, 11, 1)
    
    # Perhitungan
    nilai_diskon = harga_dasar * (persen_diskon / 100)
    harga_setelah_diskon = harga_dasar - nilai_diskon
    
    nilai_pajak = harga_setelah_diskon * (persen_pajak / 100)
    harga_akhir = harga_setelah_diskon + nilai_pajak
    
    # Hasil
    st.metric(label="Harga Awal", value=format_rp(harga_dasar))
    
    st.markdown("---")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric(label=f"Diskon ({persen_diskon}%)", 
                  value=f"- {format_rp(nilai_diskon)}", 
                  delta="Pengurangan")
        st.caption("Harga setelah diskon.")
        
    with col2:
        st.metric(label="Harga Setelah Diskon", 
                  value=format_rp(harga_setelah_diskon))
        st.caption("Dasar perhitungan pajak.")
        
    with col3:
        st.metric(label=f"Pajak ({persen_pajak}%)", 
                  value=f"+ {format_rp(nilai_pajak)}", 
                  delta="Penambahan")
        st.caption("Dihitung dari harga setelah diskon.")

    st.markdown("##") # Jarak
    st.metric(label="💸 Total Pembayaran Akhir", 
              value=format_rp(harga_akhir))
              
    st.markdown("---")
    st.subheader("💡 Rumus Kunci")
    st.latex(r"\text{Harga Setelah Diskon} = \text{Harga Awal} \times \left(1 - \frac{\text{Diskon}}{100}\right)")
    st.latex(r"\text{Harga Akhir} = \text{Harga Setelah Diskon} \times \left(1 + \frac{\text{Pajak}}{100}\right)")

# ====================================================================
# MODUL 3: BRUTO, NETTO, & TARA
# ====================================================================
elif topik_pilihan == "3. Bruto, Netto, & Tara":
    
    st.subheader("Konsep Berat Kemasan")
    
    # Input Interaktif
    bruto = st.slider("Bruto (Berat Kotor, Kemasan + Isi) (kg):", 1, 100, 50)
    persen_tara = st.slider("Persentase Tara (Berat Kemasan) (%):", 0.0, 10.0, 2.0, 0.1)
    
    # Perhitungan
    tara_kg = bruto * (persen_tara / 100)
    netto = bruto - tara_kg
    
    # Hasil
    st.metric(label="Bruto (Berat Kotor)", 
              value=f"{bruto:.2f} kg", 
              help="Total berat, termasuk kemasan dan isi.")
              
    st.markdown("---")
    col1, col2 = st.columns(2)
    
    with col1:
        st.metric(label=f"Tara (Berat Kemasan) ({persen_tara}%)", 
                  value=f"{tara_kg:.2f} kg", 
                  delta_color="off")
        st.caption("Berat kemasan atau bungkus.")
        
    with col2:
        st.metric(label="Netto (Berat Bersih)", 
                  value=f"{netto:.2f} kg", 
                  delta=f"Telah dikurangi {tara_kg:.2f} kg Tara")
        st.caption("Berat isi produk saja.")
        
    st.markdown("---")
    st.subheader("💡 Rumus Kunci")
    st.latex(r"\text{Tara} = \frac{\text{Persentase Tara}}{100} \times \text{Bruto}")
    st.latex(r"\text{Netto} = \text{Bruto} - \text{Tara}")
    
    st.markdown("""
    
    """)

# ====================================================================
# MODUL 4: BUNGA TUNGGAL
# ====================================================================
elif topik_pilihan == "4. Bunga (Tunggal)":
    
    st.subheader("Simulasi Tabungan atau Pinjaman")
    
    # Input Interaktif
    pokok = st.slider("Pokok Tabungan / Pinjaman (M):", 1_000_000, 100_000_000, 10_000_000, 1_000_000)
    bunga_tahunan = st.slider("Persentase Bunga Tahunan (%):", 1.0, 20.0, 5.0, 0.1)
    lama_periode_bulan = st.slider("Lama Periode (Bulan):", 1, 60, 12)
    
    # Perhitungan Bunga Tunggal
    persen_bunga_bulan = bunga_tahunan / 12
    bunga_total = pokok * (bunga_tahunan / 100) * (lama_periode_bulan / 12)
    nilai_akhir = pokok + bunga_total
    
    # Hasil
    col1, col2 = st.columns(2)
    
    with col1:
        st.metric(label="Pokok Modal/Pinjaman (M)", value=format_rp(pokok))
        st.metric(label="Bunga Tahunan", value=f"{bunga_tahunan}%")
        st.metric(label="Lama Periode", value=f"{lama_periode_bulan} Bulan")

    with col2:
        st.metric(label="Total Bunga yang Diperoleh", 
                  value=format_rp(bunga_total), 
                  delta=f"{format_rp(bunga_total)} ({bunga_tahunan/12 * lama_periode_bulan:.2f}% dari M)")
        st.metric(label="Total Nilai Akhir", value=format_rp(nilai_akhir))
        
    st.markdown("---")
    st.subheader("💡 Rumus Kunci Bunga Tunggal")
    st.latex(r"Bunga = M \times \frac{b}{100} \times \frac{t}{12}")
    st.caption("Keterangan: $M$ = Pokok, $b$ = Persentase Bunga Tahunan, $t$ = Lama dalam Bulan.")
