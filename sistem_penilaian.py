import streamlit as st

st.set_page_config(page_title="Sistem Penilaian", layout="wide")

st.markdown("""
<style>
.main {
    background: radial-gradient(circle at top, #0b1220, #020617);
    color: white;
}
section[data-testid="stSidebar"] {
    background: #020617;
}
.logo {
    font-size: 18px;
    font-weight: bold;
}
.menu-item button {
    width: 100%;
    background: transparent;
    color: #94a3b8;
    text-align: left;
    border-radius: 10px;
}
.menu-item button:hover {
    background: rgba(56,189,248,0.1);
    color: white;
}
.active button {
    background: linear-gradient(90deg,#3b82f6,#6366f1);
    color: white;
}
.card {
    background: #0f172a;
    padding: 20px;
    border-radius: 15px;
    border: 1px solid #1e293b;
    margin-bottom: 20px;
}
.header {
    display:flex;
    justify-content:space-between;
    align-items:center;
}
.badge {
    padding:5px 10px;
    border-radius:8px;
    font-weight:bold;
}
.table-row {
    display:flex;
    justify-content:space-between;
    align-items:center;
    padding:14px 16px;
    border-bottom:1px solid #1e293b;
}
.table-row:hover {
    background:#1e293b;
}
.left {
    display:flex;
    flex-direction:column;
}
.nama {
    font-weight:600;
}
.ket {
    font-size:12px;
    color:#64748b;
}
.nilai {
    font-weight:500;
}
.right {
    display:flex;
    align-items:center;
}
</style>
""", unsafe_allow_html=True)

if "users" not in st.session_state:
    st.session_state.users = {
        "guru": {"password": "123", "role": "guru"},
        "murid": {"password": "123", "role": "murid"}
    }

if "login" not in st.session_state:
    st.session_state.login = False

if "role" not in st.session_state:
    st.session_state.role = ""

if "menu" not in st.session_state:
    st.session_state.menu = "Dashboard"

if "data" not in st.session_state:
    st.session_state.data = [
        {"nama":"Andi Saputra","nilai":88,"grade":"A"},
        {"nama":"Budi Santoso","nilai":75,"grade":"B"},
    ]

def get_grade(n):
    if n>=89: return "A"
    elif n>=76: return "B"
    elif n>=55: return "C"
    elif n>=30: return "D"
    else: return "E"

def keterangan(g):
    return {
        "A":"Sangat Baik",
        "B":"Baik",
        "C":"Cukup",
        "D":"Kurang",
        "E":"Sangat Kurang"

    }[g]

def color(g):
    return {"A":"#22c55e","B":"#3b82f6","C":"#eab308","D":"#ef4444","E":"#dc2626"}[g]

if not st.session_state.login:

    col1,col2,col3=st.columns([1,2,1])
    with col2:
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.markdown("<h2 style='text-align:center'>Login</h2>", unsafe_allow_html=True)
        u=st.text_input("Username")
        p=st.text_input("Password",type="password")
        r=st.radio("Role",["guru","murid"],horizontal=True)
        if st.button("Login"):
            if u in st.session_state.users:
                if st.session_state.users[u]["password"]==p and st.session_state.users[u]["role"]==r:
                    st.session_state.login=True
                    st.session_state.role=r
                    st.session_state.menu="Dashboard"
                    st.rerun()
            st.error("Login gagal")
        st.markdown("</div>", unsafe_allow_html=True)

else:

    with st.sidebar:

        st.markdown("<div class='logo'>🎓 Sistem Penilaian</div>", unsafe_allow_html=True)
        st.markdown(f"<small>Login sebagai: {st.session_state.role}</small>", unsafe_allow_html=True)

        def btn(label,key):
            active="active" if st.session_state.menu==key else ""
            st.markdown(f"<div class='menu-item {active}'>", unsafe_allow_html=True)
            if st.button(label):
                st.session_state.menu=key
            st.markdown("</div>", unsafe_allow_html=True)

        st.markdown("### Menu")

        if st.session_state.role == "guru":
            btn("Dashboard","Dashboard")
            btn("Tambah Nilai","Tambah")
            btn("Data Nilai","Data")
            btn("Edit Data","Edit")
            btn("Hapus Data","Hapus")
        else:
            btn("Dashboard","Dashboard")
            btn("Lihat Nilai","Lihat")

        st.markdown("---")

        if st.button("Logout"):
            st.session_state.login=False
            st.rerun()

    menu = st.session_state.menu

    st.markdown(f"<div class='header'><h2>{menu}</h2><div>{st.session_state.role.capitalize()} 🟢 Online</div></div>", unsafe_allow_html=True)

    if menu == "Dashboard":
        st.markdown("<div class='card'>Sistem ini menggunakan Rule-Based (IF-THEN) untuk menentukan grade.</div>", unsafe_allow_html=True)

    elif menu == "Tambah" and st.session_state.role == "guru":
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        nama = st.text_input("Nama")
        nilai = st.number_input("Nilai",0,100)

        if st.button("Simpan"):
            if nama.strip() == "":
                st.error("Nama tidak boleh kosong")
            else:
                grade = get_grade(nilai)
                st.session_state.data.append({
                    "nama": nama,
                    "nilai": nilai,
                    "grade": grade
                })
                st.success("Berhasil ditambahkan")

        st.markdown("</div>", unsafe_allow_html=True)

    elif menu == "Data":
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        for d in st.session_state.data:
            ket = keterangan(d["grade"])
            st.markdown(f"""
            <div class='table-row'>
                <div class='left'>
                    <div class='nama'>{d['nama']}</div>
                    <div class='ket'>{ket}</div>
                </div>
                <div class='nilai'>{d['nilai']}</div>
                <div class='right'>
                    <span class='badge' style='background:{color(d['grade'])}'>{d['grade']}</span>
                </div>
            </div>
            """, unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

    elif menu == "Edit" and st.session_state.role == "guru":

        nama_list = [d["nama"] for d in st.session_state.data]

        st.markdown("<div class='card'>", unsafe_allow_html=True)

        selected_name = st.selectbox("Pilih Data", nama_list)
        selected_index = nama_list.index(selected_name)

        data = st.session_state.data[selected_index]

        col1, col2 = st.columns(2)

        with col1:
            nama = st.text_input("Nama", value=data["nama"])
        with col2:
            nilai = st.number_input("Nilai", 0, 100, value=data["nilai"])

        g = get_grade(nilai)
        ket = keterangan(g)

        st.markdown(f"""
        <div class='card'>
            <b>Preview</b><br>
            <span class='badge' style='background:{color(g)}'>{g}</span> - {ket}
        </div>
        """, unsafe_allow_html=True)

        if st.button("Update Data"):
            if nama.strip() == "":
                st.error("Nama tidak boleh kosong")
            else:
                st.session_state.data[selected_index] = {
                    "nama": nama,
                    "nilai": nilai,
                    "grade": g
                }
                st.success("Data berhasil diupdate")

        st.markdown("</div>", unsafe_allow_html=True)

    elif menu == "Hapus" and st.session_state.role == "guru":

        nama_list = [d["nama"] for d in st.session_state.data]

        st.markdown("<div class='card'>", unsafe_allow_html=True)
        selected_name = st.selectbox("Pilih Data", nama_list, key="hapus")
        index = nama_list.index(selected_name)

        if st.button("Hapus"):
            st.session_state.data.pop(index)
            st.success("Dihapus")
            st.rerun()

        st.markdown("</div>", unsafe_allow_html=True)

    elif menu == "Lihat" and st.session_state.role == "murid":
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        for d in st.session_state.data:
            ket = keterangan(d["grade"])
            st.markdown(f"""
            <div class='table-row'>
                <div class='left'>
                    <div class='nama'>{d['nama']}</div>
                    <div class='ket'>{ket}</div>
                </div>
                <div class='nilai'>{d['nilai']}</div>
                <div class='right'>
                    <span class='badge' style='background:{color(d['grade'])}'>{d['grade']}</span>
                </div>
            </div>
            """, unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)