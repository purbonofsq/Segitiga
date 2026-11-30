# --- Kajian Tafsir Luqman - Majelis Ainurrahman ---
# --- Program Proyeksi Surat Al Quran ---

# 1. DATA DASAR: DAFTAR 114 SURAT AL-QUR'AN BESERTA JUMLAH AYAT
# Format: {Nomor Surat: [Nama Surat, Jumlah Ayat]}
SURAT_DATA = {
    1: ["Al-Fatihah", 7], 2: ["Al-Baqarah", 286], 3: ["Ali 'Imran", 200], 4: ["An-Nisa'", 176],
    5: ["Al-Ma'idah", 120], 6: ["Al-An'am", 165], 7: ["Al-A'raf", 206], 8: ["Al-Anfal", 75],
    9: ["At-Taubah", 129], 10: ["Yunus", 109], 11: ["Hud", 123], 12: ["Yusuf", 111],
    13: ["Ar-Ra'd", 43], 14: ["Ibrahim", 52], 15: ["Al-Hijr", 99], 16: ["An-Nahl", 128],
    17: ["Al-Isra'", 111], 18: ["Al-Kahf", 110], 19: ["Maryam", 98], 20: ["Taha", 135],
    21: ["Al-Anbiya'", 112], 22: ["Al-Hajj", 78], 23: ["Al-Mu'minun", 118], 24: ["An-Nur", 64],
    25: ["Al-Furqan", 77], 26: ["Asy-Syu'ara", 227], 27: ["An-Naml", 93], 28: ["Al-Qasas", 88],
    29: ["Al-'Ankabut", 69], 30: ["Ar-Rum", 60], 31: ["Luqman", 34], 32: ["As-Sajdah", 30],
    33: ["Al-Ahzab", 73], 34: ["Saba'", 54], 35: ["Fatir", 45], 36: ["Yasin", 83],
    37: ["As-Saffat", 182], 38: ["Sad", 88], 39: ["Az-Zumar", 75], 40: ["Ghafir", 85],
    41: ["Fussilat", 54], 42: ["Asy-Syura", 53], 43: ["Az-Zukhruf", 89], 44: ["Ad-Dukhan", 59],
    45: ["Al-Jathiyah", 37], 46: ["Al-Ahqaf", 35], 47: ["Muhammad", 38], 48: ["Al-Fath", 29],
    49: ["Al-Hujurat", 18], 50: ["Qaf", 45], 51: ["Adz-Dzariyat", 60], 52: ["At-Tur", 49],
    53: ["An-Najm", 62], 54: ["Al-Qamar", 55], 55: ["Ar-Rahman", 78], 56: ["Al-Waqi'ah", 96],
    57: ["Al-Hadid", 29], 58: ["Al-Mujadalah", 22], 59: ["Al-Hasyr", 24], 60: ["Al-Mumtahanah", 13],
    61: ["As-Saff", 14], 62: ["Al-Jumu'ah", 11], 63: ["Al-Munafiqun", 11], 64: ["At-Taghabun", 18],
    65: ["At-Talaq", 12], 66: ["At-Tahrim", 12], 67: ["Al-Mulk", 30], 68: ["Al-Qalam", 52],
    69: ["Al-Haqqah", 52], 70: ["Al-Ma'arij", 44], 71: ["Nuh", 28], 72: ["Al-Jinn", 28],
    73: ["Al-Muzzammil", 20], 74: ["Al-Muddassir", 56], 75: ["Al-Qiyamah", 40], 76: ["Al-Insan", 31],
    77: ["Al-Mursalat", 50], 78: ["An-Naba'", 40], 79: ["An-Nazi'at", 46], 80: ["Abasa", 42],
    81: ["At-Takwir", 29], 82: ["Al-Infitar", 19], 83: ["Al-Mutaffifin", 36], 84: ["Al-Insyiqaq", 25],
    85: ["Al-Buruj", 22], 86: ["At-Tariq", 17], 87: ["Al-A'la", 19], 88: ["Al-Ghasyiyah", 26],
    89: ["Al-Fajr", 30], 90: ["Al-Balad", 20], 91: ["Asy-Syams", 15], 92: ["Al-Lail", 21],
    93: ["Ad-Duha", 11], 94: ["Al-Insyirah", 8], 95: ["At-Tin", 8], 96: ["Al-'Alaq", 19],
    97: ["Al-Qadr", 5], 98: ["Al-Bayyinah", 8], 99: ["Az-Zalzalah", 8], 100: ["Al-'Adiyat", 11],
    101: ["Al-Qari'ah", 11], 102: ["At-Takasur", 8], 103: ["Al-'Asr", 3], 104: ["Al-Humazah", 9],
    105: ["Al-Fil", 5], 106: ["Quraisy", 4], 107: ["Al-Ma'un", 7], 108: ["Al-Kausar", 3],
    109: ["Al-Kafirun", 6], 110: ["An-Nasr", 3], 111: ["Al-Lahab", 5], 112: ["Al-Ikhlas", 4],
    113: ["Al-Falaq", 5], 114: ["An-Nas", 6]
}

def hitung_proyeksi(nomor_surat_awal):
    """
    Menghitung dan menampilkan Proyeksi Surat Al-Qur'an.
    
    Aturan Modulo: Jika Jml Ayat > 114, gunakan ((Jml Ayat - 1) % 114) + 1.
    Aturan Berhenti: Jika Nomor Surat (N) sudah pernah muncul (K < N).
    """
    
    # 2. Inisialisasi
    proyeksi_ke = 1
    nomor_surat_saat_ini = nomor_surat_awal
    history_nomor_surat = set()
    hasil_proyeksi = []

    # 3. Looping Proyeksi
    while nomor_surat_saat_ini not in history_nomor_surat:
        
        # Ambil data surat
        if nomor_surat_saat_ini not in SURAT_DATA:
            # Seharusnya tidak terjadi jika input valid
            hasil_proyeksi.append([proyeksi_ke, nomor_surat_saat_ini, "TIDAK DITEMUKAN", "-"])
            break
            
        nama_surat, jumlah_ayat = SURAT_DATA[nomor_surat_saat_ini]
        history_nomor_surat.add(nomor_surat_saat_ini)
        
        # Simpan hasil iterasi saat ini
        hasil_proyeksi.append([proyeksi_ke, nomor_surat_saat_ini, nama_surat, jumlah_ayat])
        
        # Tentukan Nomor Surat berikutnya (dari Jumlah Ayat)
        next_nomor_surat_raw = jumlah_ayat
        
        # Terapkan Aturan Modulo 114
        if next_nomor_surat_raw > 114:
            next_nomor_surat = ((next_nomor_surat_raw - 1) % 114) + 1
            # Keterangan untuk tampilan
            keterangan_modulo = f"({next_nomor_surat_raw} > 114, Modulo {next_nomor_surat})"
        else:
            next_nomor_surat = next_nomor_surat_raw
            keterangan_modulo = f"({next_nomor_surat_raw})"
            
        # Pindah ke iterasi berikutnya
        nomor_surat_saat_ini = next_nomor_surat
        proyeksi_ke += 1

    # Tambahkan baris penutup yang memicu perulangan
    # Nomor Surat saat ini adalah yang sudah ada di history (titik henti)
    surat_ulang = SURAT_DATA.get(nomor_surat_saat_ini, ["Surat Tidak Ditemukan", "-"])
    hasil_proyeksi.append([proyeksi_ke, nomor_surat_saat_ini, surat_ulang[0], "STOP"])
    
    # Cari di proyeksi ke berapa perulangan itu terjadi
    indeks_ulang = [i for i, row in enumerate(hasil_proyeksi) if row[1] == nomor_surat_saat_ini]
    
    # 4. Menampilkan Hasil Proyeksi
    tampilkan_output(nomor_surat_awal, hasil_proyeksi, indeks_ulang)

def tampilkan_output(nomor_surat_awal, hasil_proyeksi, indeks_ulang):
    """Menampilkan hasil proyeksi dalam format minimalis."""
    
    # A. Header Sederhana
    print("=" * 35)
    print("📚 KAJIAN TAFSIR LUQMAN 📚")
    print("       Majelis Ainurrahman")
    print("-" * 35)
    print("## 🎯 Proyeksi Surat Al Quran")
    print(f"Surat Awal: {nomor_surat_awal} - {SURAT_DATA[nomor_surat_awal][0]} ({SURAT_DATA[nomor_surat_awal][1]} Ayat)")
    print("-" * 35)
    
    # B. Tabel Minimalis
    print("{:<3} {:<6} {:<15} {:<5}".format("No", "Surat", "Nama", "Ayat"))
    print("-" * 35)
    
    for i, row in enumerate(hasil_proyeksi):
        # row: [proyeksi_ke, nomor_surat, nama_surat, jumlah_ayat/STOP]
        
        penanda = ""
        # Tandai baris penghentian
        if row[3] == "STOP":
             penanda = f"  <-- BERHENTI (Ulang ke Proyeksi {indeks_ulang[0] + 1})"
        
        print("{:<3} {:<6} {:<15} {:<5}{}".format(
            row[0],
            row[1],
            row[2][:14] + '..' if len(row[2]) > 15 else row[2],
            row[3] if row[3] != 'STOP' else "-",
            penanda
        ))
        
        # Tambahkan pemisah visual setelah baris terakhir sebelum STOP
        if i == len(hasil_proyeksi) - 2:
            print("-" * 35)


    # C. Keterangan
    print("=" * 35)
    print(f"Total Proyeksi: {len(hasil_proyeksi) - 1} langkah.")
    print("Perulangan terjadi pada Nomor Surat:", nomor_surat_awal if len(indeks_ulang) <= 1 else hasil_proyeksi[indeks_ulang[0]][1])
    print("-" * 35)
    # print("CATATAN: Jika Jml Ayat > 114, hasil diputar kembali (Modulo 114).")


# --- 5. User Input dan Eksekusi ---

def main():
    """Fungsi utama untuk mengambil input dari pengguna."""
    while True:
        try:
            input_surat = input("Masukkan Nomor Surat Awal (1-114): ")
            nomor_surat = int(input_surat)
            
            if 1 <= nomor_surat <= 114:
                print("\nMenghitung proyeksi...")
                hitung_proyeksi(nomor_surat)
                break
            else:
                print("⚠️ Nomor Surat harus antara 1 sampai 114.")
        except ValueError:
            print("⚠️ Input tidak valid. Harap masukkan angka.")
        except KeyboardInterrupt:
            print("\nProgram dihentikan.")
            break

# Jalankan program
if __name__ == "__main__":
    main()