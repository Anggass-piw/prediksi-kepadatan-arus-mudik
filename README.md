# prediksi-kepadatan-arus-mudik

![Language](https://img.shields.io/badge/Language-Python-3776AB?style=flat-square)
![Category](https://img.shields.io/badge/Domain-Transportasi%20%26%20Mobilitas-6366F1?style=flat-square)
![Portfolio](https://img.shields.io/badge/Portfolio-Indonesia%20Applied%20Math-0F172A?style=flat-square)

Peramalan volume kendaraan arus mudik dengan SARIMAX musiman 12 bulan, deteksi puncak berbasis skor-z, dan dashboard Plotly interaktif.

![Preview prediksi-kepadatan-arus-mudik](assets/preview.png)

## Struktur Proyek

```
prediksi-kepadatan-arus-mudik/
├── .gitignore
├── requirements.txt
├── data/
│   ├── mudik_volume.csv
├── notebooks/
│   ├── pola_musiman.ipynb
├── src/
│   ├── dashboard.py
│   ├── peak_detector.py
│   ├── sarimax_model.py
```

## Cara Menjalankan

```bash
pip install -r requirements.txt
python src/sarimax_model.py
python src/peak_detector.py
python src/dashboard.py
```

Dashboard tersimpan di `dashboard_mudik.html`; notebook di `notebooks/pola_musiman.ipynb`.

## Catatan Data

Data di folder `data/` adalah data sintetis/contoh yang dihasilkan dengan seed tetap
agar proyek dapat dijalankan langsung. Ganti dengan data asli (BMKG, BPS, OpenStreetMap,
dsb.) dengan skema kolom yang sama.

## Lisensi

MIT

---

> Bagian dari portofolio **100 Proyek Matematika Terapan & Pemodelan Data Indonesia** oleh [@Anggass-piw](https://github.com/Anggass-piw).
