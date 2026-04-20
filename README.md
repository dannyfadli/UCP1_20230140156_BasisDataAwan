# CNBC Indonesia News Crawler (Environmental Sustainability)

Proyek ini merupakan **web crawler berbasis Python** yang mengambil berita dari CNBC Indonesia dan menyimpannya ke MongoDB, dengan fokus pada topik **Environmental Sustainability (Lingkungan & Keberlanjutan)**.

---

## Fitur Utama

- Crawling berita dari halaman `/news`
- Mengambil detail berita:
  - Judul
  - Tanggal
  - Author
  - Kategori
  - Isi berita
  - Thumbnail
- Filter berita berdasarkan tema *Environmental Sustainability*
- Penyimpanan ke MongoDB (Atlas / lokal)
- Menghindari data duplikat
- Fallback parsing (anti error HTML tidak konsisten)
- Bisa dijalankan otomatis (Task Scheduler)

---

## Teknologi yang Digunakan

- Python 3.x
- Requests
- BeautifulSoup4
- MongoDB (PyMongo)
- python-dotenv
- Regex (re)

---

## Alur Sistem (Flow)

START
↓
Ambil halaman https://www.cnbcindonesia.com/news

↓
Ekstrak semua link berita
↓
Hapus duplikat link
↓
Loop setiap link:
↓
Cek apakah sudah ada di database?
↓
YA → Skip
↓
TIDAK →
↓
Ambil halaman detail berita
↓
Ekstrak data:
- Judul
- Tanggal (meta / regex)
- Author
- Isi berita
- Thumbnail
↓
Filter keyword (Environmental Sustainability)
↓
Validasi data
↓
Simpan ke MongoDB
↓
END


---

## Struktur Project
project-folder/
│
├── crawler.py # Script utama crawler
├── db.py # Koneksi MongoDB
├── .env # Konfigurasi URI database
├── log.txt # Log crawling (opsional)
└── README.md # Dokumentasi


---

## Konfigurasi Database

### 1. Buat file `.env`


---

### 2. Contoh `db.py`

```python
from pymongo import MongoClient
import os
from dotenv import load_dotenv

load_dotenv()

client = MongoClient(os.getenv("MONGO_URI"))
db = client["news_db"]
collection = db["articles"]

pip install requests beautifulsoup4 pymongo python-dotenv

python crawler.py

{
  "_id": "ObjectId(...)",
  "url": "https://www.cnbcindonesia.com/news/...",
  "judul": "Indonesia Dorong Energi Hijau",
  "tanggal": "18 April 2026",
  "author": "CNBC Indonesia",
  "kategori": "news",
  "isi": "Isi lengkap berita...",
  "thumbnail": "https://image.jpg"
}
