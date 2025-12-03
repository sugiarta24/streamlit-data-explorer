# requirements.txt
streamlit
pandas
plotly
scikit-learn


# README.md

# 📊 Streamlit Data Explorer
Aplikasi Streamlit sederhana yang dapat digunakan untuk menjelajahi data, mengunggah file CSV, serta menampilkan beberapa jenis visualisasi interaktif menggunakan Plotly.

---

## 🚀 Cara Menjalankan Secara Lokal

1. Pastikan Python sudah terpasang.
2. Clone atau download repository ini.
3. Install dependensi:

```bash
pip install -r requirements.txt
```

4. Jalankan aplikasi:

```bash
streamlit run streamlit_app.py
```

5. Buka browser dan akses:
```
http://localhost:8501
```

---

## 🌐 Deploy ke Streamlit Cloud
Agar aplikasi bisa online dan diakses publik:

1. Upload file berikut ke GitHub:
   - `streamlit_app.py`
   - `requirements.txt`
   - `README.md` (opsional)

2. Buka: https://share.streamlit.io
3. Login menggunakan akun GitHub.
4. Pilih repository dan klik **Deploy**.

Streamlit akan otomatis men-deploy aplikasi Anda.

---

## 📂 Struktur Folder yang Disarankan
```
my-streamlit-app/
│── streamlit_app.py
│── requirements.txt
│── README.md
```

---

## ✨ Fitur Aplikasi
- Upload file CSV
- Gunakan dataset sample IRIS
- Visualisasi:
  - Scatter plot
  - Histogram
  - Boxplot
  - Line chart (group mean)
- Statistik deskriptif otomatis
- Download kembali dataset dalam format CSV

---

## 📧 Kontak
Jika ingin menambah fitur baru, Anda bisa menghubungi pengembang atau membuat pull request di repository GitHub Anda.
