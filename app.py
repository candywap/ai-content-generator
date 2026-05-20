import streamlit as st
import google.generativeai as genai
import os
from dotenv import load_dotenv

# Mainkan environment variables dari file .env jika ada
load_dotenv()

# Konfigurasi API Key Gemini
api_key = os.getenv("GEMINI_API_KEY")

if api_key:
    genai.configure(api_key=api_key)
else:
    st.warning("⚠️ API Key tidak ditemukan. Silakan masukkan di sidebar atau buat file .env")

# Konfigurasi Halaman Streamlit
st.set_page_config(page_title="AI Content Generator", page_icon="📝", layout="centered")

st.title("📝 AI Content Generator")
st.write("Buat caption media sosial, artikel blog, atau email promosi secara instan menggunakan kekuatan Gemini AI.")

# Sidebar untuk opsi input cadangan API Key
with st.sidebar:
    st.header("⚙️ Pengaturan")
    if not api_key:
        input_key = st.text_input("Masukkan Gemini API Key:", type="password")
        if input_key:
            genai.configure(api_key=input_key)
            api_key = input_key
            st.success("API Key berhasil dimuat!")
            
    # Pilihan tipe konten
    content_type = st.selectbox(
        "Pilih Tipe Konten:",
        ["Caption Instagram", "Artikel Blog", "Email Promosi", "Ide Konten YouTube"]
    )
    
    # Pilihan Tone of Voice
    tone = st.selectbox(
        "Pilih Gaya Bahasa (Tone):",
        ["Profesional", "Kasual/Santai", "Inspiratif", "Persuasif/Promotif"]
    )

# Area Input Utama
topic = st.text_area("Apa topik atau produk yang ingin kamu buatkan kontennya?", 
                     placeholder="Contoh: Sepatu lari lokal yang ramah lingkungan dan anti-slip...")

keywords = st.text_input("Kata Kunci (Keywords) - Pisahkan dengan koma:", placeholder="Contoh: ramah lingkungan, produk lokal, olahraga")

# Tombol Eksekusi
if st.button("Generate Konten ✨", type="primary"):
    if not api_key:
        st.error("Silakan masukkan API Key terlebih dahulu di sidebar atau file .env!")
    elif not topic:
        st.warning("Mohon isi topik konten terlebih dahulu!")
    else:
        with st.spinner("Sedang memikirkan konten terbaik untukmu... 🧠"):
            try:
                # Membuat struktur prompt otomatis berdasarkan pilihan user
                prompt = f"""
                Kamu adalah seorang Content Creator dan Copywriter ahli. 
                Buatlah sebuah {content_type} berdasarkan informasi berikut:
                - Topik/Produk: {topic}
                - Gaya Bahasa (Tone): {tone}
                - Kata Kunci yang wajib dimasukkan: {keywords}
                
                Berikan hasil yang menarik, rapi, terstruktur, dan siap pakai. Jika relevan (seperti caption), berikan rekomendasi hashtag di akhir.
                """
                
                # Memanggil model Gemini (menggunakan gemini-1.5-flash untuk kecepatan maksimal)
                model = genai.GenerativeModel("gemini-1.5-flash")
                response = model.generate_content(prompt)
                
                # Menampilkan Hasil
                st.success("Hasil Konten Berhasil Dibuat!")
                st.markdown("---")
                st.markdown(response.text)
                st.markdown("---")
                
                # Fitur copy text sederhana
                st.caption("Tips: Blok teks di atas lalu tekan Ctrl+C (atau Cmd+C) untuk menyalin.")
                
            except Exception as e:
                st.error(f"Terjadi kesalahan saat menghubungi AI: {e}")