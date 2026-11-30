# Evaluasi Program & Logika Skrip Python di Repositori `Segitiga`

Berdasarkan analisis isi kode pada `gabungan_py.txt` (9 program di luar skrip penggabung itu sendiri), **tidak ada satu pun berkas yang bisa disebut "paling baru dan stabil secara mutlak"** karena masing-masing mewakili tahap evolusi atau eksperimen yang berbeda. Namun, jika dinilai dari kelengkapan fitur, cakupan puncak `1–91`, dan alur siklik, **`SegitigaWanitaHVVH.py`** merupakan kandidat paling matang di keluarga Segitiga Wanita, sedangkan **`SegitigaWanitaV20.py`** dan **`testSegitigaV30.py`** membawa perubahan aturan penamaan atau definisi `H` dan `V` yang perlu diverifikasi kesesuaiannya dengan definisi acuan Anda.

---

## 1. Ringkasan Status & Perbandingan Program

* **`SegitigaStrAbjad.py`**: Versi paling dasar (`buat_segitiga`, tampilkan segitiga 13 baris dari deret siklik `U` berisi 91 angka, lalu simpan ke `.tsv`). Belum mencakup logika `H`, `V`, maupun pemetaan siklus `HA_TO_AB` (`1–33`).
* **`SegitigaStrAbjad-NilaiHV.py`**: Eksperimen awal `H` dan `V` pada satu segitiga menggunakan rumus `baris_V` heuristik (`6`, `10`, atau `(puncak % 7) + 5`). Belum memakai `HA_TO_AB`, dan segitiga 13 baris tidak memiliki `baris_V = 10` sehingga berpotensi jatuh ke *default* `6`.
* **`SegitigaWanitaVertikal.py`**: Memperkenalkan tabel `HA_TO_AB` (33 entri) dan mengambil `V` dari baris ke-7 segitiga `AB`, tetapi khusus untuk `1 <= puncak <= 33`. Untuk `puncak > 33`, hanya menggeser indeks `+ 21` tanpa siklus `HA` dan tanpa mencetak segitiga `AB`.
* **`SegitigaWanitaHV-v10.py`**: Memisahkan visualisasi dan tabel perbandingan `SegitigaWanitaHV` (`H` dari `HA`, `V` dari `AB`) serta `SegitigaWanitaVH` (`V` dari `HA`, `H` dari `AB`), tetapi `AB` hanya dihitung untuk `1 <= puncak <= 33` (di luar rentang itu `V` atau `H` menjadi kosong `[]`).
* **`SegitigaWanita-R1.py`**: Menggabungkan siklus `HA_siklus = (puncak - 1) % 33 + 1` untuk puncak `1–91`, ekspor CSV *batch* `1–33` (pola dan tabel nilai), serta analisis interaktif puncak `1–91` dengan ekspor CSV.
* **`SegitigaWanitaHVVH.py`**: Memiliki alur siklus `1–91`, perbandingan `SegitigaWanitaHV` vs `SegitigaWanitaVH`, dan ekspor CSV per puncak seperti `SegitigaWanita-R1.py`, tetapi menghapus menu *batch* CSV `1–33` agar alurnya lebih ringkas.
* **`SegitigaWanitaV20.py`**: Berfokus pada visualisasi dua segitiga (`HA` merah untuk posisi miring, `AB` biru untuk baris ke-7) untuk puncak `1–91` dengan `HA` siklik `(puncak - 1) % 33 + 1`, tanpa fitur simpan CSV.
* **`testSegitigaV30.py`**: Skrip eksperimen pertukaran label/definisi (`H` dan `V` dibalik: posisi miring di `HA` disebut `V`, dan baris ke-7 di `AB` disebut `H`, lengkap dengan *wrapper* `ekstrak_V_asli` dan `ekstrak_H_asli`) serta tanpa simpan CSV.
* **`Proyeksi/ProyeksiSurat.py`**: Program terpisah untuk kajian proyeksi 114 surat Al-Qur'an berdasarkan jumlah ayat dan modulo `114` hingga terjadi perulangan; tidak terkait langsung dengan deret 91 atau segitiga `H` dan `V`.

---

## 2. Bedah Logika Inti yang Sama di Skrip Segitiga

Berikut alur inti yang digunakan di seluruh variasi skrip segitiga:

* **Deret siklik `U` (91 elemen)**
  * Mencari posisi `idx = U.index(puncak)` lalu menyusun rotasi siklik `S = U[idx:] + U[:idx]`.
* **Pembentukan segitiga 13 baris**
  * Mengisi `S` ke baris `1` hingga `13` (jumlah elemen per baris `1, 2, ..., 13`, total `91` elemen: $13 	imes 14 / 2 = 91$).
* **Ekstraksi posisi miring (7 titik)**
  * Mengambil koordinat `(0,0), (2,1), (4,2), (6,3), (8,4), (10,5), (12,6)`—setiap langkah turun 2 baris dan bergeser 1 kolom (`baris_idx` genap `0..12`, `kolom_idx` `0..6`).
* **Ekstraksi baris ke-7 (indeks `6`)**
  * Mengambil 7 elemen pertama `segitiga[6][:7]` dari segitiga puncak `AB`.

---

## 3. Cacat Logika & Hal yang Perlu Diwaspadai

* **Posisi `print()` baris baru pada loop cetak segitiga `AB` (`SegitigaWanita-R1.py` & `SegitigaWanitaHVVH.py`)**: Pada fungsi `tampilkan_segitigaWanitaHV` dan `tampilkan_segitigaWanitaVH`, baris `if j == len(baris) - 1: print()` berada di dalam loop `j`, bukan di luar loop `j` setelah pencetakan seluruh elemen satu baris selesai.
* **Potensi `TypeError` saat mencetak tabel bila elemen bernilai `None`**: Pada `tampilkan_tabel_H_V` di `SegitigaWanitaV20.py` dan `testSegitigaV30.py`, pemformatan `{H[i]:2}` atau `{V[i]:2}` dapat memicu `TypeError` jika ada nilai `None`.
* **Perbedaan definisi `H` dan `V` antar-versi**: Pastikan terlebih dahulu apakah definisi resmi yang Anda gunakan adalah **`H` dari posisi miring & `V` dari baris ke-7 `AB`** (`SegitigaWanita-R1.py` / `SegitigaWanitaHVVH.py`) atau justru sudah dibalik seperti pada `testSegitigaV30.py`.

---

## 4. Rekomendasi Langkah Berikutnya

* **Untuk analisis interaktif + ekspor CSV puncak `1–91`**: Jadikan **`SegitigaWanitaHVVH.py`** (atau **`SegitigaWanita-R1.py`** bila masih membutuhkan *batch* CSV `1–33`) sebagai acuan utama, lalu rapikan posisi `print()` penutup baris pada blok pencetakan segitiga `AB`.
* **Untuk merapikan repositori `Segitiga`**: Pindahkan skrip lama atau eksperimen yang tidak lagi dipakai ke folder arsip/eksperimen setelah dipastikan satu berkas rujukan utama, dan dokumentasikan aturan `H`, `V`, serta `HA_TO_AB` di `README.md`.
