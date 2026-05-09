# Post Manager — Tugas 5 Threading & REST API

Aplikasi desktop berbasis PySide6 untuk mengelola data post menggunakan REST API nyata dengan implementasi multi-threading agar antarmuka tetap responsif selama proses request API berjalan.

Project ini dibuat untuk memenuhi Tugas 5 mata kuliah Pemrograman Visual.

---

# 📌 Deskripsi Project

Post Manager adalah aplikasi desktop CRUD yang terhubung langsung ke REST API:

https://api.pahrul.my.id/api/posts

Aplikasi mampu:

- menampilkan seluruh post
- melihat detail post
- menambahkan post baru
- mengedit post
- menghapus post
- menampilkan komentar
- menangani error API
- menjalankan semua request menggunakan thread terpisah

---

# ✨ Fitur Utama

## ✅ Menampilkan Semua Post

Mengambil seluruh data post dari API menggunakan method GET dan menampilkannya dalam tabel interaktif.

Kolom yang ditampilkan:

- ID
- Title
- Author
- Status

---

## ✅ Detail Post

Saat user memilih salah satu post pada tabel, aplikasi akan menampilkan:

- title
- body
- author
- slug
- status
- daftar komentar

pada panel detail di sebelah kanan.

---

## ✅ Tambah Post

User dapat menambahkan post baru menggunakan form input.

Field:

- Title
- Author
- Slug
- Status
- Body

Aplikasi juga:

- melakukan validasi field kosong
- auto-generate slug dari title
- menangani validasi slug unik dari server

---

## ✅ Edit Post

Post yang dipilih dapat diperbarui menggunakan method PUT.

Perubahan akan langsung diperbarui pada tabel dan detail panel.

---

## ✅ Hapus Post

Post dapat dihapus menggunakan method DELETE.

Fitur:

- dialog konfirmasi
- warning cascade delete
- update tabel otomatis setelah delete berhasil

---

## ✅ Multi-Threading

Semua request API dijalankan menggunakan `QThread`.

Tujuan:

- mencegah UI freeze
- menjaga aplikasi tetap responsif
- memisahkan network process dari main UI thread

---

## ✅ Error Handling

Aplikasi menangani:

- timeout
- koneksi gagal
- error response API
- validasi 422 dari server
- field slug duplicate

---

# 🧠 Teknologi yang Digunakan

| Teknologi | Keterangan               |
| --------- | ------------------------ |
| Python    | Bahasa pemrograman utama |
| PySide6   | Framework GUI desktop    |
| REST API  | Komunikasi data          |
| QThread   | Multi-threading          |
| JSON      | Format pertukaran data   |

---

# 📁 Struktur Folder

```bash
post_manager/
│
├── main.py
│
├── core/
│   ├── __init__.py
│   ├── config.py
│   └── api_worker.py
│
├── models/
│   ├── __init__.py
│   └── post_table_model.py
│
├── ui/
│   ├── __init__.py
│   ├── main_window.py
│   ├── detail_panel.py
│   ├── post_form_dialog.py
│   └── styles.py
│
├── assets/
│   └── foto1.png
│
└── README.md
```

---

# ⚙️ Instalasi

## 1. Clone / Download Project

```bash
git clone https://github.com/tehtongtjie/T6-week11-.git
```

atau download manual project zip.

---

## 2. Install Dependency

Pastikan Python sudah terinstall.

Install PySide6:

```bash
pip install PySide6
```

---

# ▶️ Menjalankan Program

Masuk ke folder project:

```bash
cd post_manager
```

Jalankan aplikasi:

```bash
python main.py
```

---

# 🔥 Implementasi Threading

Semua network request dijalankan menggunakan class:

```python
ApiWorker(QThread)
```

Request yang berjalan di thread terpisah:

- GET all posts
- GET detail post
- POST new post
- PUT update post
- DELETE post

Dengan implementasi ini:

- UI tetap smooth
- aplikasi tidak hang saat request berjalan
- proses network lebih aman dan terstruktur

---

# 🌐 Endpoint API

| Method | Endpoint          | Fungsi                 |
| ------ | ----------------- | ---------------------- |
| GET    | `/api/posts`      | Menampilkan semua post |
| GET    | `/api/posts/{id}` | Detail satu post       |
| POST   | `/api/posts`      | Menambahkan post       |
| PUT    | `/api/posts/{id}` | Mengedit post          |
| DELETE | `/api/posts/{id}` | Menghapus post         |

---

# 📸 Screenshot Aplikasi

## 🖥️ Tampilan Utama

![Main Window](assets/foto1.png)
![Main Window](assets/foto2.png)
![Main Window](assets/foto3.png)

---

# ✅ Ketentuan Tugas yang Sudah Dipenuhi

| Requirement                               | Status |
| ----------------------------------------- | ------ |
| CRUD lengkap                              | ✅     |
| REST API                                  | ✅     |
| GET / POST / PUT / DELETE                 | ✅     |
| Multi-threading                           | ✅     |
| UI tidak freeze                           | ✅     |
| Error handling                            | ✅     |
| Validasi slug unik                        | ✅     |
| Loading state                             | ✅     |
| Detail post + comments                    | ✅     |
| Tombol edit/delete aktif saat row dipilih | ✅     |

---

# 🧩 Arsitektur Program

Project dipisahkan menjadi beberapa module agar:

- lebih rapi
- mudah maintenance
- scalable
- tidak terjadi spaghetti code

Struktur:

- `core/` → network & config
- `models/` → table model
- `ui/` → seluruh tampilan GUI
- `assets/` → screenshot/documentation

---

# 👨‍💻 Author

### Lalu Rifqi Ramadhan

Mahasiswa Teknik Informatika  
Universitas Mataram

---

# 📌 Catatan

Aplikasi menggunakan API publik untuk kebutuhan pembelajaran dan implementasi konsep:

- REST API
- Multi-threading
- Desktop GUI Programming
- MVC-like modular structure
