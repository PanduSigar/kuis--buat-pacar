import streamlit as st

# 1. Konfigurasi Halaman
st.set_page_config(page_title="Special for You ❤️", page_icon="💖", layout="centered")

# 2. Desain Tampilan (CSS)
st.markdown("""
    <style>
    .main {
        background-color: #fff5f7;
    }
    .stButton>button {
        width: 100%;
        border-radius: 25px;
        height: 3em;
        background-color: #ff4b6b;
        color: white;
        font-weight: bold;
        border: none;
    }
    .stButton>button:hover {
        background-color: #ff758f;
        border: none;
    }
    h1, h2, h3 {
        color: #ff4b6b;
        text-align: center;
    }
    .stTextInput>div>div>input {
        text-align: center;
    }
    </style>
    """, unsafe_allow_html=True)

# 3. Inisialisasi Alur (Session State)
if 'step' not in st.session_state:
    st.session_state.step = 1

# --- HALAMAN 1: PEMBUKA ---
if st.session_state.step == 1:
    st.title("Halo Sayang! ✨")
    st.write("### Aku punya kejutan kecil buat kamu...")
    st.write("Tapi sebelum lihat isinya, kamu harus lewatin tantangan kecil ini dulu ya. Siap?")
    
    if st.button("Siap, Mulai! 🚀"):
        st.session_state.step = 2
        st.rerun()

# --- HALAMAN 2: PERTANYAAN TANGGAL ---
elif st.session_state.step == 2:
    st.title("Tantangan #1 📝")
    st.subheader("Apa yang kamu paling suka dari aku?")
    st.write("(Contoh jawaban: tangan , perut, dll... Tapi jangan jawab 'semua' ya, itu terlalu mainstream 😜)")
    
    jawaban = st.text_input("Ketik di sini...", placeholder="Apa yang kamu suka?")
    
    if st.button("Cek Jawaban"):
        # SILAKAN GANTI "tangan" dengan hal yang kamu suka dari pasangan kalian
        if "tangan" in jawaban.lower():
            st.success("owh jadi itu yang kamu suka dari aku 🥰")
            st.session_state.step = 3
            st.rerun()
        else:
            st.error("cuukup tau aja gwe mah ")

# --- HALAMAN 3: UNGGAH FOTO (SYARAT LANJUT) ---
elif st.session_state.step == 3:
    st.title("Tantangan #2 📸")
    st.subheader("Unggah foto kita yang paling kamu suka!")
    st.write("pap dulu lagi ngapain baru boleh lanjut 😜")
    
    file_foto = st.file_uploader("Pilih foto dari galeri", type=["jpg", "jpeg", "png"])
    
    if file_foto is not None:
        st.image(file_foto, caption="Foto pilihan kamu ✨", use_container_width=True)
        st.success("cantik banget pliss 😍")
        
        if st.button("Lanjut ke Tantangan Terakhir"):
            st.session_state.step = 4
            st.rerun()
    else:
        st.info("Ayo upload fotonya dulu ya sayang...")

# --- HALAMAN 4: PERTANYAAN LOGIKA ---
elif st.session_state.step == 4:
    st.title("Tantangan Terakhir 😤")
    st.subheader("Kalau aku tiba-tiba ngilang karena ketiduran, kamu bakal...")
    
    opsi = st.radio("Pilih tindakan kamu:", [
        "Marah-marah di WhatsApp", 
        "Sabar nungguin sampe bangun terus minta jajan", 
        "Nangis di pojokan"
    ])
    
    if st.button("Kirim Jawaban"):
        if opsi == "Sabar nungguin sampe bangun terus minta jajan":
            st.success("Pinter! Gitu dong, itu baru pacar aku ❤️")
            st.session_state.step = 5
            st.rerun()
        else:
            st.warning("Yakin? Pilih jawaban yang lebih 'bijaksana' dong 😜")

# --- HALAMAN 5: HADIAH/PENUTUP ---
elif st.session_state.step == 5:
    st.balloons() # Animasi balon
    st.snow()     # Animasi salju agar romantis
    
    st.title("Selamat! Kamu Berhasil 🎉")
    st.write("### I Love You So Much! ❤️")
    
    st.info("Makasih ya udah mau main kuis kecil ini. Aku seneng banget punya kamu!")
    
    # Kamu bisa ganti link gambar di bawah ini dengan foto kamu sendiri
    st.image("ilot_melong.png", caption="Forever Together")
    
    if st.button("Ulangi dari Awal"):
        st.session_state.step = 1
        st.rerun()