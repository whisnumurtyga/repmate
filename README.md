# 🏋️ RepMate

Your Personal Gym Companion.

RepMate adalah dashboard latihan Push, Pull, dan Leg untuk mencentang set, melihat panduan gerakan, dan memantau progres selama sesi gym. Progres disimpan terpisah untuk setiap jenis latihan selama sesi Streamlit.

## Menjalankan RepMate

Gunakan Python 3.11 atau lebih baru. Jalankan perintah berikut dari direktori `repmate/`.

```sh
python -m venv .venv
```

Aktifkan lingkungan virtual dengan `.\.venv\Scripts\Activate.ps1` di Windows PowerShell atau `source .venv/bin/activate` di macOS dan Linux. Kemudian jalankan perintah berikut.

```sh
python -m pip install -r requirements.txt
streamlit run app.py
```

## Program latihan

| Program | Blok latihan | Set utama | Estimasi |
| --- | ---: | ---: | ---: |
| Push Day V1 | 6 | 18 | 60 menit |
| Pull Day V1 | 5 | 15 | 60 menit |
| Leg Day V1 | 6 | 17 | 60 menit |
| Leg Day V1, mode pengenalan | 6 | 12 | 60 menit |

Pilih program secara manual. Centang set setelah menyelesaikan kedua gerakan pada superset, ketiga tahap pada drop set, atau kedua kaki pada split squat. Mode pengenalan Leg menggunakan dua set per blok dan menyembunyikan set ketiga saat aktif. Set ketiga yang sudah dicentang akan kembali terlihat saat mode dinonaktifkan. Reset latihan memerlukan konfirmasi dan berlaku untuk program yang sedang dipilih.

Urutan, repetisi, beban, panduan gerakan, dan referensi disimpan di [data/workouts.json](data/workouts.json). Gunakan `null` untuk beban atau repetisi yang belum ditentukan. Panduan menampilkan tempat penampung bila gambar referensi belum tersedia. Petunjuk menambahkan gambar berlisensi tersedia di [aset referensi](assets/exercises/README.md).

## Branding

Judul tab adalah **RepMate — Your Personal Gym Companion** dan ikonnya **🏋️**. Tema gelap memakai aksen `#A3E635`, latar `#111318`, dan latar kartu `#20242C`. Tema untuk lokal dan deployment tersimpan di [.streamlit/config.toml](.streamlit/config.toml).

## Deploy ke Streamlit Community Cloud

1. Push isi `repmate/` sebagai root repositori GitHub bernama `repmate`, sehingga `app.py`, `requirements.txt`, dan `.streamlit/config.toml` berada di root.
2. Di Streamlit Community Cloud, pilih **Create app** dan gunakan repositori serta branch yang berisi proyek RepMate.
3. Isi **Main file path** dengan `app.py`. Gunakan Python 3.11 atau lebih baru. Untuk **App URL**, gunakan subdomain `repmate` jika tersedia.
4. Klik **Deploy**. Periksa judul tab, ikon, dan tema di aplikasi yang sudah berjalan.

[Panduan deploy Streamlit Community Cloud](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/deploy) · [Struktur file untuk Community Cloud](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/file-organization)
