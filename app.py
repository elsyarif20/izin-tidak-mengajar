import streamlit as st
import pandas as pd
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from io import BytesIO
import datetime
import os
import json
import base64
from pathlib import Path

# --- PAGE CONFIG ---
st.set_page_config(
    page_title="Formulir Izin Tidak Mengajar",
    page_icon="📝",
    layout="wide"
)

# --- FILE PATHS ---
DATA_FILE = "perizinan_data.csv"
CONFIG_FILE = "config.json"

# --- CUSTOM CSS ---
st.markdown("""
<style>
    .stApp {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
    }
    .main-container {
        padding: 2rem;
        background-color: rgba(255, 255, 255, 0.95);
        border-radius: 20px;
        box-shadow: 0 10px 30px rgba(0,0,0,0.1);
        max-width: 900px;
        margin: auto;
    }
    h1 {
        color: #1e3a8a;
        font-family: 'Inter', sans-serif;
        font-weight: 800;
        text-align: center;
    }
    .contact-card {
        background-color: white;
        padding: 1rem;
        border-radius: 10px;
        border-left: 5px solid #2563eb;
        margin-bottom: 10px;
        box-shadow: 0 2px 5px rgba(0,0,0,0.05);
        color: #333;
    }
</style>
""", unsafe_allow_html=True)

# --- CONFIG HELPERS ---
def load_config():
    if os.path.exists(CONFIG_FILE):
        with open(CONFIG_FILE, "r") as f:
            return json.load(f)
    return {"admin_password": "admin123"}

def save_config(config):
    with open(CONFIG_FILE, "w") as f:
        json.dump(config, f, indent=4)

def generate_pdf(data):
    buffer = BytesIO()
    c = canvas.Canvas(buffer, pagesize=letter)
    width, height = letter

    # Add content to the PDF
    c.setFont("Helvetica-Bold", 16)
    c.drawCentredString(width / 2.0, height - 50, "FORMULIR IZIN TIDAK MENGAJAR")
    c.setFont("Helvetica", 12)
    c.drawCentredString(width / 2.0, height - 70, "SMP - SMA - TMMIA")
    
    c.line(50, height - 85, width - 50, height - 85)

    c.setFont("Helvetica", 12)
    y_position = height - 120
    line_height = 25

    fields = [
        ("Nama Guru", data["Nama"]),
        ("Hari", data["Hari"]),
        ("Unit", data["Unit"]),
        ("Jenis Perizinan", data["Jenis"]),
        ("Kelas", data["Kelas"]),
        ("Mata Pelajaran", data["Mapel"]),
        ("Jam Ke", data["Jam"]),
        ("Total Jam", data["Total"]),
        ("Tugas Mengajar", data["Tugas"])
    ]

    for label, value in fields:
        c.drawString(60, y_position, f"{label}:")
        c.drawString(200, y_position, str(value))
        y_position -= line_height

    # Handle multi-line deskripsi
    y_position -= 10
    c.drawString(60, y_position, "Deskripsi Perizinan:")
    y_position -= line_height
    
    import textwrap
    wrapped_desc = textwrap.wrap(str(data.get("Deskripsi", "")), width=80)
    for line in wrapped_desc:
        c.drawString(60, y_position, line)
        y_position -= 20

    c.line(50, y_position - 20, width - 50, y_position - 20)

    # Signature area
    y_position -= 60
    c.drawString(80, y_position, "Pemohon,")
    c.drawString(width - 200, y_position, "Mengetahui,")
    
    y_position -= 60
    c.drawString(80, y_position, f"({data['Nama']})")
    c.drawString(width - 200, y_position, "(.......................................)")

    c.showPage()
    c.save()
    buffer.seek(0)
    return buffer

# --- DATA HELPERS ---
def save_data(new_data):
    if os.path.exists(DATA_FILE):
        df = pd.read_csv(DATA_FILE)
        df = pd.concat([df, pd.DataFrame([new_data])], ignore_index=True)
    else:
        df = pd.DataFrame([new_data])
    df.to_csv(DATA_FILE, index=False)

def get_data():
    if os.path.exists(DATA_FILE):
        return pd.read_csv(DATA_FILE)
    return pd.DataFrame()

# --- CONSTANTS ---
DAFTAR_PIKET = [
    {"nama": "Anwar Alif", "telp": "0838-3196-5340"},
    {"nama": "Muhammad Zaki", "telp": "0857-1106-2554"},
    {"nama": "Muhammad Ihsan", "telp": "0859-3025-4688"},
    {"nama": "Nurizal Muzaki", "telp": "0813-8843-6337"},
    {"nama": "M. Fikri Amrullah", "telp": "0859-3025-4688"},
    {"nama": "M. Hasby Putra", "telp": "0895-6320-14090", "ket": "(Non Mukim)"},
    {"nama": "Muhamad Mashur", "telp": "0823-1095-9548", "ket": "(Non Mukim)"},
]

MATA_PELAJARAN = [
    "PAI", "BHS. INDONESIA", "MTK", "MTK TL", "FISIKA", "KIMIA", "BIOLOGI", "IPA", "IPS", 
    "EKONOMI", "GEOGRAFI", "SOSIOLOGI", "SEJARAH", "ANTROPOLOGI", "BHS. INGGRIS", 
    "GRAMMAR", "PKN", "SENI BUDAYA", "PENJAS", "INFORMATIKA", "LIFE SKILL", 
    "BAHASA SUNDA", "BHS ARAB NON MUKIM", "TAMRIN LUGHOH", "INSYA", "MUTHOLA'AH", 
    "NAHWU", "SHOROF", "FIQIH", "USHUL FIQH", "FAROID", "ALQUR'AN", "ULUMUL QUR'AN", 
    "TAHFIZ", "TAFSIR", "TAJWID", "BACA TULIS QUR'AN", "HADIS", "MUSTHOLAH HADITS", 
    "BALAGHOH", "AQIDAH", "TARBIYAH", "TARIKH ISLAM", "MAHFUDZAT", "IMLA", "KHOT"
]

KELAS_SMP = [
    "1 A", "1 B", "1 C", "1 D", "1 E", "1 F",
    "2 A", "2 B", "2 C", "2 D", "2 E", "2 F", "2 G",
    "3 A", "3 B", "3 C", "3 D", "3 E", "3 F",
    "7-4 NM", "8-4 NM", "9-4 NM", "9-8 NM"
]

KELAS_SMA = [
    "4 A", "4 B",
    "5 A", "5 B", "5 C", "5 D",
    "6 A", "6 B", "6 C", "6 D",
    "1 Int. A", "1 Int. B",
    "2 Int. IPA", "2 Int. IPS",
    "3 Int. IPA", "3 Int. IPS",
    "X A NM", "X B NM",
    "XI IPA NM", "XI IPS NM",
    "XII IPA NM", "XII IPS NM"
]

# --- INITIAL LOAD ---
config = load_config()

# --- SIDEBAR & AUTH ---
if 'is_admin' not in st.session_state:
    st.session_state.is_admin = False

with st.sidebar:
    st.title("🛡️ Panel Kontrol")
    if not st.session_state.is_admin:
        with st.expander("Login Admin"):
            password_input = st.text_input("Password", type="password")
            if st.button("Login"):
                if password_input == config["admin_password"]:
                    st.session_state.is_admin = True
                    st.rerun()
                else:
                    st.error("Password Salah")
    else:
        st.success("Mode Admin Aktif")
        if st.button("Logout"):
            st.session_state.is_admin = False
            st.rerun()
            
    st.write("---")
    st.title("📞 Kontak Piket")
    for p in DAFTAR_PIKET:
        st.markdown(f"""
        <div class="contact-card">
            <strong>{p['nama']}</strong><br/>{p['telp']}<br/><small>{p.get('ket','')}</small>
        </div>
        """, unsafe_allow_html=True)

# --- MAIN NAVIGATION ---
if st.session_state.is_admin:
    tab1, tab2, tab3 = st.tabs(["📋 Formulir Input", "📊 Ruang Admin (Rekap)", "⚙️ Pengaturan"])
else:
    tab1 = st.container()
    tab2 = tab3 = None

# --- TAB 1: FORMULIR ---
with tab1:
    st.markdown('<div class="main-container">', unsafe_allow_html=True)
    st.markdown("<h1>📝 FORMULIR IZIN TIDAK MENGAJAR</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align:center;'>SMP - SMA - TMMIA Tahun Ajaran 2025/2026</p>", unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    with col1:
        hari = st.selectbox("Hari *", ["SENIN", "SELASA", "RABU", "KAMIS", "JUM'AT", "SABTU"])
        nama = st.text_input("Nama Guru *")
        unit = st.radio("Unit *", ["SMP", "SMA", "TMMIA"], horizontal=True)
        jenis = st.selectbox("Jenis Perizinan *", ["IZIN SAKIT", "IZIN KEPERLUAN KEDINASAN", "IZIN KEPERLUAN PRIBADI"])
    
    with col2:
        if unit == "SMP":
            kelas_list = st.multiselect("Kelas *", KELAS_SMP)
        elif unit == "SMA":
            kelas_list = st.multiselect("Kelas *", KELAS_SMA)
        else:
            kelas_tmmia = [k for k in KELAS_SMP + KELAS_SMA if "NM" not in k]
            kelas_list = st.multiselect("Kelas *", kelas_tmmia)
        
        mapel = st.selectbox("Mata Pelajaran *", MATA_PELAJARAN)
        jam = st.multiselect("Jam Ke *", [str(i) for i in range(1, 11)])
        total = st.selectbox("Total Jam *", [f"{i} jam" for i in range(1, 11)])

    deskripsi = st.text_area("Deskripsi Perizinan *")
    tugas = st.text_area("Tugas Mengajar *")
    surat_dokter = st.file_uploader("Surat Dokter (Opsional)", type=["pdf", "png", "jpg"])
    
    submitted = st.button("Submit & Simpan", type="primary", use_container_width=True)

    if submitted:
        if not nama or not deskripsi or not tugas:
            st.error("Mohon lengkapi semua field wajib!")
        else:
            data = {
                "Timestamp": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "Hari": hari,
                "Nama": nama,
                "Unit": unit,
                "Jenis": jenis,
                "Kelas": ", ".join(kelas_list),
                "Mapel": mapel,
                "Jam": ", ".join(jam),
                "Total": total,
                "Deskripsi": deskripsi,
                "Tugas": tugas,
                "File Surat": surat_dokter.name if surat_dokter else ""
            }
            
            # Save uploaded file if any
            if surat_dokter:
                uploads_dir = Path("uploads")
                uploads_dir.mkdir(exist_ok=True)
                file_path = uploads_dir / f"{datetime.datetime.now().strftime('%Y%m%d%H%M%S')}_{surat_dokter.name}"
                with open(file_path, "wb") as f:
                    f.write(surat_dokter.getbuffer())
                    
            save_data(data)
            
            # Generate PDF and store in session state
            pdf_buffer = generate_pdf(data)
            st.session_state['pdf_download'] = {
                'data': pdf_buffer.getvalue(),
                'filename': f"Surat_Izin_{nama.replace(' ', '_')}_{datetime.date.today()}.pdf"
            }
            
            st.success("Data berhasil disimpan!")
            st.balloons()
            
    if 'pdf_download' in st.session_state:
        st.download_button(
            label="📄 Download Surat Izin (PDF)",
            data=st.session_state['pdf_download']['data'],
            file_name=st.session_state['pdf_download']['filename'],
            mime="application/pdf",
            type="primary"
        )
        
    st.markdown("</div>", unsafe_allow_html=True)

# --- TAB 2: RUANG ADMIN ---
if tab2:
    with tab2:
        st.markdown("<h1>📊 Rekapitulasi Perizinan</h1>", unsafe_allow_html=True)
        df = get_data()
        
        if not df.empty:
            st.write(f"Total Record: {len(df)}")
            
            # Filters
            col_a, col_b = st.columns(2)
            with col_a:
                f_hari = st.multiselect("Filter Hari", options=df["Hari"].unique())
            with col_b:
                f_unit = st.multiselect("Filter Unit", options=df["Unit"].unique())
            
            filtered_df = df.copy()
            if f_hari:
                filtered_df = filtered_df[filtered_df["Hari"].isin(f_hari)]
            if f_unit:
                filtered_df = filtered_df[filtered_df["Unit"].isin(f_unit)]
            
            st.dataframe(filtered_df, use_container_width=True)
            
            # Export
            csv = filtered_df.to_csv(index=False).encode('utf-8')
            st.download_button(
                label="📥 Download Rekap (CSV)",
                data=csv,
                file_name=f"rekap_perizinan_{datetime.date.today()}.csv",
                mime='text/csv',
            )
        else:
            st.info("Belum ada data yang tersimpan.")

# --- TAB 3: PENGATURAN ---
if tab3:
    with tab3:
        st.markdown("<h1>⚙️ Pengaturan Akun Admin</h1>", unsafe_allow_html=True)
        st.write("Gunakan formulir di bawah ini untuk mengganti password admin.")
        
        with st.form("change_password_form"):
            old_pwd = st.text_input("Password Lama", type="password")
            new_pwd = st.text_input("Password Baru", type="password")
            confirm_pwd = st.text_input("Konfirmasi Password Baru", type="password")
            
            update_btn = st.form_submit_button("Update Password")
            
            if update_btn:
                if old_pwd != config["admin_password"]:
                    st.error("Password Lama Salah!")
                elif new_pwd != confirm_pwd:
                    st.error("Konfirmasi Password Baru tidak cocok!")
                elif len(new_pwd) < 4:
                    st.error("Password Baru minimal 4 karakter!")
                else:
                    config["admin_password"] = new_pwd
                    save_config(config)
                    st.success("Password berhasil diperbarui!")
                    st.balloons()
