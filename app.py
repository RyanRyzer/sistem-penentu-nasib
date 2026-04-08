import streamlit as st

st.title("🧠 Sistem Cerdas Penentu Nasib Hari Ini")
st.write("Sistem ini akan menentukan apa yang harus kamu lakukan hari ini 😈")

nama = st.text_input("Nama kamu")
tidur = st.slider("Jam tidur semalam", 0, 12)
mood = st.selectbox("Mood kamu sekarang", ["Hancur", "Biasa aja", "Semangat"])
uang = st.number_input("Uang di dompet (Rp)", 0)
deadline = st.selectbox("Ada deadline?", ["Tidak ada", "Santai", "Mendesak"])

if st.button("Tentukan Nasib"):
    if tidur < 4 and mood == "Hancur":
        hasil = "💀 Kamu butuh tidur, bukan produktivitas. Rebahan sekarang juga."
    
    elif uang < 20000 and deadline == "Mendesak":
        hasil = "🔥 Kamu miskin dan tertekan. Ini saatnya mode survival. Fokus kerja!"
    
    elif mood == "Semangat" and tidur >= 6:
        hasil = "🚀 Hari ini kamu bisa jadi versi terbaik dirimu. Gas produktif!"
    
    elif deadline == "Tidak ada" and uang > 100000:
        hasil = "😎 Hidup aman. Saatnya healing atau jajan sesuatu yang mahal."
    
    elif mood == "Hancur" and uang > 50000:
        hasil = "🛒 Solusi terbaik: beli makanan enak. Mood > logika."
    
    elif tidur < 5 and deadline == "Mendesak":
        hasil = "☕ Ngopi + panik = kombinasi sempurna. Kerja sekarang!"
    
    elif mood == "Biasa aja":
        hasil = "🤖 Kamu di mode NPC. Lakukan rutinitas biasa saja."
    
    else:
        hasil = "🌀 Sistem bingung. Hari ini unpredictable. Hati-hati dengan keputusanmu."

    st.success(f"Halo {nama}, keputusan hari ini:\n\n{hasil}")