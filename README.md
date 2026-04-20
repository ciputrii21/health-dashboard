# 🏥 COVID-19 Global Health Dashboard

![Python](https://img.shields.io/badge/Python-3.10-blue)
![Dash](https://img.shields.io/badge/Dash-2.0-lightblue)
![Plotly](https://img.shields.io/badge/Plotly-5.0-purple)
![Status](https://img.shields.io/badge/Status-Complete-brightgreen)

## 📌 Project Overview

This project builds an interactive web dashboard to visualize global COVID-19
trends including cases, deaths, and vaccinations across 243 countries from 2020 to 2023.

## 📌 Gambaran Project

Project ini membangun dashboard web interaktif untuk memvisualisasikan tren
COVID-19 global termasuk kasus, kematian, dan vaksinasi di 243 negara dari 2020 hingga 2023.

---

## 🎯 Objectives / Tujuan

**English:**

- Build an end-to-end data pipeline from raw CSV to interactive dashboard
- Analyze global COVID-19 case trends over time
- Compare case, death, and vaccination metrics across countries
- Identify which continents and countries were most severely impacted

**Indonesia:**

- Membangun pipeline data dari CSV mentah hingga dashboard interaktif
- Menganalisis tren kasus COVID-19 global dari waktu ke waktu
- Membandingkan metrik kasus, kematian, dan vaksinasi antar negara
- Mengidentifikasi benua dan negara yang paling terdampak

---

## 📊 Key Findings / Hasil Analisis

**English:**

- Over **689 million cases** and **6.2 million deaths** were recorded globally
- Global cases peaked sharply in early 2022 driven by the Omicron variant,
  with daily new cases reaching over 40 million at its highest point
- The **United States, China, and India** consistently ranked as the top 3
  countries by total cases
- **Europe and Asia** accounted for the largest share of global cases by continent
- Vaccination rollout accelerated significantly from mid-2021,
  reaching **2.4 billion** total vaccinations globally
- Countries with higher GDP per capita generally achieved faster
  vaccination coverage

**Indonesia:**

- Lebih dari **689 juta kasus** dan **6,2 juta kematian** tercatat secara global
- Kasus global mencapai puncak tajam pada awal 2022 akibat varian Omicron,
  dengan kasus harian baru mencapai lebih dari 40 juta pada titik tertingginya
- **Amerika Serikat, China, dan India** secara konsisten masuk peringkat 3
  negara teratas berdasarkan total kasus
- **Eropa dan Asia** menyumbang porsi kasus global terbesar berdasarkan benua
- Peluncuran vaksinasi meningkat signifikan sejak pertengahan 2021,
  mencapai **2,4 miliar** total vaksinasi secara global
- Negara dengan GDP per kapita lebih tinggi umumnya mencapai
  cakupan vaksinasi lebih cepat

---

## 📂 Dataset

| Info             | Detail                                                                |
| ---------------- | --------------------------------------------------------------------- |
| Source / Sumber  | [Our World in Data — COVID-19](https://github.com/owid/covid-19-data) |
| Rows / Baris     | ~300,000+ rows                                                        |
| Columns / Kolom  | 67 columns                                                            |
| Period / Periode | 2020 – 2023                                                           |
| Update           | Daily / Setiap hari                                                   |

> ⚠️ Dataset tidak disertakan karena ukurannya besar (~80MB).
> Download manual di: https://github.com/owid/covid-19-data

---

## 🛠️ Tools & Libraries

| Tool        | Kegunaan                      |
| ----------- | ----------------------------- |
| Python 3.10 | Bahasa pemrograman utama      |
| Pandas      | Cleaning & transformasi data  |
| Plotly      | Visualisasi grafik interaktif |
| Dash        | Framework web dashboard       |

---

## 📁 File Structure / Struktur File

health-dashboard/
├── app.py # Dashboard utama (layout + callbacks)
├── data_prep.py # Pipeline cleaning & transformasi data
├── .gitignore # File yang diabaikan Git
└── README.md # Dokumentasi project ini

---

## 🚀 How to Run / Cara Menjalankan

**English:**

1. Clone this repository
2. Download the dataset from the link above and place it in the project folder
3. Install dependencies
4. Run the app and open browser at `http://127.0.0.1:8050`

**Indonesia:**

1. Clone repository ini
2. Download dataset dari link di atas dan letakkan di folder project
3. Install library yang dibutuhkan
4. Jalankan app dan buka browser di `http://127.0.0.1:8050`

```bash
git clone https://github.com/ciputrii21/health-dashboard.git
cd health-dashboard
pip install pandas plotly dash
python app.py
```

---

## 👤 Author / Penulis

- GitHub: [@ciputrii21](https://github.com/ciputrii21)

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).
