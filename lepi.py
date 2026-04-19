import streamlit as st

st.set_page_config(page_title="Sistem Rekomendasi Laptop", layout="wide")

st.markdown("""
<style>
body {
    background: linear-gradient(135deg, #0f172a, #1e293b);
}

.title {
    text-align:center;
    font-size:38px;
    font-weight:600;
    color:#e2e8f0;
    margin-bottom:10px;
}

.subtitle {
    text-align:center;
    color:#94a3b8;
    margin-bottom:30px;
}

.card {
    background: rgba(255,255,255,0.04);
    backdrop-filter: blur(12px);
    border-radius:18px;
    padding:20px;
    margin-top:20px;
    box-shadow: 0 6px 25px rgba(0,0,0,0.4);
}

.score {
    font-size:18px;
    font-weight:bold;
    color:#22c55e;
}

.reason {
    color:#cbd5f5;
    font-size:14px;
}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="title">Sistem Rekomendasi Laptop</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Berbasis Rule-Based System (IF–THEN)</div>', unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    penggunaan = st.selectbox("Kebutuhan", ["Gaming", "Programming", "Desain Grafis", "Office", "Multimedia"])
    budget = st.selectbox("Budget", ["< 5 juta", "5 - 10 juta", "10 - 15 juta", "> 15 juta"])

with col2:
    portabilitas = st.selectbox("Mobilitas", ["Ringan", "Sedang", "Tidak penting"])
    baterai = st.selectbox("Baterai", ["Tahan lama", "Standar"])
    storage = st.selectbox("Storage", ["SSD", "HDD", "Bebas"])

if st.button("Proses Rekomendasi"):

    laptops = [
        {
            "nama": "ASUS ROG Strix G16",
            "kategori": "Gaming",
            "budget": "> 15 juta",
            "portabilitas": "Tidak penting",
            "baterai": "Standar",
            "storage": "SSD",
            "detail": "Intel Core i7 Gen 13, RTX 4060, RAM 16GB, SSD 512GB"
        },
        {
            "nama": "Lenovo Legion 5",
            "kategori": "Gaming",
            "budget": "10 - 15 juta",
            "portabilitas": "Tidak penting",
            "baterai": "Standar",
            "storage": "SSD",
            "detail": "Ryzen 7 5800H, RTX 3050, RAM 16GB, SSD 512GB"
        },
        {
            "nama": "MacBook Air M1",
            "kategori": "Programming",
            "budget": "10 - 15 juta",
            "portabilitas": "Ringan",
            "baterai": "Tahan lama",
            "storage": "SSD",
            "detail": "Apple M1 Chip, RAM 8GB, SSD 256GB, battery up to 18 jam"
        },
        {
            "nama": "ASUS ZenBook 14",
            "kategori": "Programming",
            "budget": "10 - 15 juta",
            "portabilitas": "Ringan",
            "baterai": "Tahan lama",
            "storage": "SSD",
            "detail": "Intel i5/i7, RAM 16GB, SSD 512GB"
        },
        {
            "nama": "ASUS ProArt StudioBook",
            "kategori": "Desain Grafis",
            "budget": "> 15 juta",
            "portabilitas": "Sedang",
            "baterai": "Standar",
            "storage": "SSD",
            "detail": "Intel i7, RTX 4060, RAM 16GB+, layar 100% sRGB"
        },
        {
            "nama": "Acer Aspire 3",
            "kategori": "Office",
            "budget": "< 5 juta",
            "portabilitas": "Sedang",
            "baterai": "Standar",
            "storage": "HDD",
            "detail": "AMD Athlon / Intel Celeron, RAM 4GB, HDD 1TB"
        },
        {
            "nama": "Lenovo IdeaPad 3",
            "kategori": "Office",
            "budget": "5 - 10 juta",
            "portabilitas": "Sedang",
            "baterai": "Standar",
            "storage": "SSD",
            "detail": "Ryzen 5 / i5, RAM 8GB, SSD 512GB"
        },
        {
            "nama": "Dell XPS 13",
            "kategori": "Multimedia",
            "budget": "> 15 juta",
            "portabilitas": "Ringan",
            "baterai": "Tahan lama",
            "storage": "SSD",
            "detail": "Intel i7, RAM 16GB, SSD 512GB, layar 4K UHD"
        }
    ]

    def hitung_skor(laptop):
        skor = 0

        if laptop["kategori"] == penggunaan:
            skor += 40
        if laptop["budget"] == budget:
            skor += 20
        if laptop["portabilitas"] == portabilitas:
            skor += 15
        if laptop["baterai"] == baterai:
            skor += 15
        if laptop["storage"] == storage or storage == "Bebas":
            skor += 10

        return skor

    hasil = []

    for laptop in laptops:
        skor = hitung_skor(laptop)

        alasan = f"\
Laptop ini dipilih karena memiliki spesifikasi {laptop['detail']}. \
Berdasarkan kebutuhan {penggunaan.lower()}, laptop ini sesuai karena: "

        if penggunaan == "Gaming":
            alasan += "memiliki GPU dedicated yang mampu menjalankan game berat dengan lancar. "
        elif penggunaan == "Programming":
            alasan += "prosesor efisien dan stabil untuk compile code serta multitasking. "
        elif penggunaan == "Desain Grafis":
            alasan += "GPU kuat dan layar dengan akurasi warna tinggi untuk kebutuhan desain. "
        elif penggunaan == "Office":
            alasan += "spesifikasi cukup untuk aplikasi perkantoran tanpa beban berat. "
        elif penggunaan == "Multimedia":
            alasan += "layar berkualitas dan baterai tahan lama untuk konsumsi konten. "

        alasan += f"Selain itu, laptop ini berada pada rentang budget {laptop['budget']} dan mendukung kebutuhan mobilitas {laptop['portabilitas'].lower()}."

        hasil.append((laptop, skor, alasan))

    hasil.sort(key=lambda x: x[1], reverse=True)

    top3 = hasil[:3]

    st.markdown("### Hasil Rekomendasi")

    for data, skor, alasan in top3:
        st.markdown(f"""
        <div class="card">
            <h3>{data['nama']}</h3>
            <div class="score">Skor Kecocokan: {skor}%</div>
            <p class="reason">{alasan}</p>
        </div>
        """, unsafe_allow_html=True)

st.markdown("---")

st.markdown("### Fakta Sistem")
st.write("""
1. Spesifikasi hardware menentukan performa laptop  
2. GPU penting untuk gaming dan desain  
3. CPU dan RAM penting untuk programming  
4. Budget membatasi pilihan spesifikasi  
5. Portabilitas mempengaruhi kenyamanan penggunaan  
""")

st.markdown("### Aturan IF–THEN")
st.write("""
1. IF kategori sesuai THEN skor +40  
2. IF budget sesuai THEN skor +20  
3. IF portabilitas sesuai THEN skor +15  
4. IF baterai sesuai THEN skor +15  
5. IF storage sesuai THEN skor +10  
""")