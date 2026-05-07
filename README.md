# Aplikasi Izin Tidak Mengajar

Aplikasi berbasis web menggunakan Streamlit untuk mengelola perizinan tidak mengajar guru di lingkungan SMP - SMA - TMMIA.

## Fitur
- **Formulir Perizinan**: Input data guru, mata pelajaran, kelas, dan tugas mengajar.
- **Ekspor PDF**: Menghasilkan dokumen PDF resmi untuk setiap perizinan.
- **Ruang Admin**: Panel khusus untuk melihat rekapitulasi data dan mengunduh file CSV.
- **Manajemen Password**: Admin dapat mengganti password melalui dashboard.
- **Desain Modern**: Antarmuka responsif dengan Custom CSS.

## Instalasi
1. Clone repositori ini.
2. Instal dependensi:
   ```bash
   pip install -r requirements.txt
   ```
3. Jalankan aplikasi:
   ```bash
   streamlit run app.py
   ```

## Konfigurasi
- Password admin default adalah `admin123`.
- Data tersimpan secara lokal di `perizinan_data.csv`.
