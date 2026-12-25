# prediksi-kepadatan-arus-mudik

Peramalan volume kendaraan arus mudik dengan SARIMAX musiman 12 bulan, deteksi puncak berbasis skor-z, dan dashboard Plotly interaktif.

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
