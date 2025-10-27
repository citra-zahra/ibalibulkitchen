# IbalIbulKitchen - Aplikasi Pemesanan Makanan

IbalIbulKitchen adalah aplikasi web sederhana yang dibangun menggunakan Flask untuk sebuah restoran fiksi. Aplikasi ini memungkinkan pelanggan untuk melihat menu, memesan makanan untuk pre-order, dan bagi admin untuk melihat daftar pesanan yang masuk.

## Fitur

- **Menu Makanan**: Menampilkan daftar makanan yang tersedia beserta deskripsi, harga, dan gambar.
- **Formulir Pemesanan**: Pelanggan dapat memilih item dari menu, memasukkan jumlah, dan mengisi data diri (nama dan kontak).
- **Konfirmasi Pesanan**: Setelah pesanan dikirim, pelanggan akan melihat halaman konfirmasi dengan ringkasan pesanan mereka.
- **Halaman Admin**: Halaman khusus untuk admin melihat semua pesanan yang masuk, diurutkan dari yang terbaru.
- **Database**: Menggunakan SQLite untuk menyimpan data produk dan pesanan.

## Teknologi

- **Backend**: Flask (Python)
- **Frontend**: HTML, CSS, Google Fonts
- **Database**: SQLite

## Instalasi & Menjalankan Aplikasi

Untuk menjalankan aplikasi ini di lingkungan lokal Anda, ikuti langkah-langkah berikut:

1.  **Clone Repository** (atau unduh file proyek ini).

2.  **Buat dan Aktifkan Virtual Environment** (opsional namun direkomendasikan):
    ```bash
    python -m venv venv
    # Windows
    venv\Scripts\activate
    # macOS/Linux
    source venv/bin/activate
    ```

3.  **Install Dependensi**:
    Pastikan Anda berada di direktori proyek (di mana file `requirements.txt` berada), lalu jalankan:
    ```bash
    pip install -r requirements.txt
    ```

4.  **Jalankan Aplikasi**:
    ```bash
    python app.py
    ```

5.  **Akses Aplikasi**:
    Buka browser Anda dan kunjungi alamat berikut:
    - **Halaman Utama**: [http://127.0.0.1:5000/](http://127.0.0.1:5000/)
    - **Halaman Admin**: [http://127.0.0.1:5000/admin](http://127.0.0.1:5000/admin)

## Struktur File

```
ibalibulkitchen/
├── app.py                # Logika utama aplikasi Flask
├── requirements.txt        # Daftar dependensi Python
├── database.db           # File database SQLite (dibuat otomatis)
├── static/
│   └── css/
│       └── style.css     # File stylesheet
└── templates/
    ├── layout.html       # Template dasar
    ├── index.html        # Halaman utama (menu & form)
    ├── confirmation.html # Halaman konfirmasi pesanan
    └── admin.html        # Halaman admin
```
