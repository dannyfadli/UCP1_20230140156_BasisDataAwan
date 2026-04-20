import requests
from bs4 import BeautifulSoup
from db import collection
import re

BASE_URL = "https://www.cnbcindonesia.com"

HEADERS = {
    "User-Agent": "Mozilla/5.0"
}

# HELPER FUNCTIONS

def extract_date(text):
    pattern = r'\d{1,2} \w+ \d{4}'
    match = re.search(pattern, text)
    return match.group(0) if match else ""

def extract_category(url):
    try:
        return url.split("/")[3]  # ambil "news"
    except:
        return ""

# AMBIL LINK BERITA

def get_articles():
    url = BASE_URL + "/news"
    res = requests.get(url, headers=HEADERS)

    soup = BeautifulSoup(res.text, "html.parser")

    links = []

    # Cari semua tag <a> dengan href yang mengandung "/news/"
    for a in soup.find_all("a", href=True):
        href = a["href"]

        if "/news/" in href:
            if not href.startswith("http"):
                href = BASE_URL + href

            # skip halaman tidak relevan
            if "/indeks/" in href:
                continue

            links.append(href)


    links = list(set(links))
    print(f" Total links found: {len(links)}")

    return links

# SCRAPE DETAIL BERITA
def scrape_detail(url):
    res = requests.get(url, headers=HEADERS)
    soup = BeautifulSoup(res.text, "html.parser")

    try:
        # JUDUL
        judul = ""
        if soup.find("h1"):
            judul = soup.find("h1").text.strip()
        elif soup.find("meta", property="og:title"):
            judul = soup.find("meta", property="og:title")["content"]

        # FULL TEXT
        full_text = soup.get_text(" ", strip=True)

        # TANGGAL
        tanggal = ""
        meta_date = soup.find("meta", {"property": "article:published_time"})
        if meta_date:
            tanggal = meta_date.get("content", "")

        if not tanggal:
            tanggal = extract_date(full_text)

        # KATEGORI
        kategori = extract_category(url)

        # AUTHOR
        author = ""
        meta_author = soup.find("meta", {"name": "author"})
        if meta_author:
            author = meta_author.get("content", "")

        if not author:
            author_tag = soup.find("div", class_="author")
            if author_tag:
                author = author_tag.text.strip()

        # ISI BERITA
        isi_list = soup.find_all("p")
        isi = " ".join([
            p.text.strip()
            for p in isi_list
            if len(p.text.strip()) > 50
        ])

        # THUMBNAIL
        thumbnail = ""
        thumb = soup.find("meta", property="og:image")
        if thumb:
            thumbnail = thumb.get("content", "")


        # FILTER TEMA LINGKUNGAN
        keywords = [
            "lingkungan", "sustainability", "iklim",
            "emisi", "energi", "green", "karbon",
            "polusi", "climate", "renewable",
            "net zero", "solar", "hijau"
        ]

        if not any(k in (judul + isi).lower() for k in keywords):
            return None
        
        data = {
            "url": url,
            "judul": judul,
            "tanggal": tanggal,
            "author": author,
            "kategori": kategori,
            "isi": isi,
            "thumbnail": thumbnail
        }

        # VALIDASI
        if not judul or len(isi) < 100:
            return None

        return data

    except Exception as e:
        print("Error parsing:", url)
        return None


# MAIN
def main():
    links = get_articles()

    if not links:
        print(" Tidak ada link ditemukan!")
        return

    for link in links:
        # skip duplikat
        if collection.find_one({"url": link}):
            print("Skip (sudah ada)")
            continue

        print(" Processing:", link)

        data = scrape_detail(link)

        if data:
            collection.insert_one(data)
            print("Saved:", data["judul"])
        else:
            print("Tidak relevan / data kosong")

# RUN
if __name__ == "__main__":
    main()