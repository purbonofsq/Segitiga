# Urutan dasar U (untuk puncak = 1)
U = [
    1, 2, 14, 3, 15, 26, 4, 16, 27, 37, 5, 17, 28, 38, 47, 6, 18, 29, 39, 48, 56, 
    7, 19, 30, 40, 49, 57, 64, 8, 20, 31, 41, 50, 58, 65, 71, 9, 21, 32, 42, 51, 
    59, 66, 72, 77, 10, 22, 33, 43, 52, 60, 67, 73, 78, 82, 11, 23, 34, 44, 53, 
    61, 68, 74, 79, 83, 86, 12, 24, 35, 45, 54, 62, 69, 75, 80, 84, 87, 89, 13, 
    25, 36, 46, 55, 63, 70, 76, 81, 85, 88, 90, 91
]

def buat_segitiga(puncak):
    """Membuat segitiga berdasarkan nilai puncak"""
    if puncak < 1 or puncak > 91:
        return None
    
    try:
        idx = U.index(puncak)
    except ValueError:
        return None
    
    S = U[idx:] + U[:idx]
    segitiga = []
    pos = 0
    for baris in range(1, 14):
        bilangan_baris = []
        for k in range(baris):
            bilangan_baris.append(S[pos])
            pos += 1
        segitiga.append(bilangan_baris)
    
    return segitiga

def ekstrak_H(segitiga):
    """Mengekstrak nilai H (diagonal utama)"""
    if segitiga is None:
        return []
    
    H = []
    # Ambil 7 elemen diagonal: baris i, kolom i (dengan penyesuaian)
    for i in range(7):
        if i < len(segitiga) and i < len(segitiga[i]):
            H.append(segitiga[i][0])  # Kolom pertama setiap baris
        else:
            break
    
    return H

def ekstrak_V(segitiga):
    """Mengekstrak nilai V (baris tertentu berdasarkan puncak)"""
    if segitiga is None:
        return []
    
    puncak = segitiga[0][0]
    
    # Tentukan baris V berdasarkan puncak
    if puncak in [1, 2]:
        baris_V = 6  # Baris ke-7
    elif puncak == 4:
        baris_V = 10  # Baris ke-11
    else:
        # Untuk puncak lain, gunakan pola: baris = (puncak % 7) + 6
        baris_V = (puncak % 7) + 5
        if baris_V >= len(segitiga):
            baris_V = 6  # Default ke baris 7 jika melebihi
    
    if baris_V < len(segitiga):
        return segitiga[baris_V]
    else:
        return []

def tampilkan_segitiga_dengan_H_V(segitiga, H, V):
    """Menampilkan segitiga dengan penanda H dan V"""
    if segitiga is None:
        return
    
    print(f"\n=== SEGITIGA DENGAN PUNCAK {segitiga[0][0]} ===")
    
    # Cari posisi baris V
    puncak = segitiga[0][0]
    if puncak in [1, 2]:
        baris_V = 6
    elif puncak == 4:
        baris_V = 10
    else:
        baris_V = (puncak % 7) + 5
        if baris_V >= len(segitiga):
            baris_V = 6
    
    for i, baris in enumerate(segitiga):
        spasi = "  " * (13 - i)
        print(spasi, end="")
        
        for j, bilangan in enumerate(baris):
            # Tandai nilai H (diagonal kiri)
            if j == 0 and i < 7 and bilangan in H:
                print(f"\033[91m{bilangan:2}\033[0m ", end="")  # Merah
            # Tandai nilai V (seluruh baris)
            elif i == baris_V and bilangan in V:
                print(f"\033[94m{bilangan:2}\033[0m ", end="")  # Biru
            else:
                print(f"{bilangan:2} ", end="")
        print()
    
    print("\nKeterangan:")
    print("\033[91mMerah\033[0m = Nilai H")
    print("\033[94mBiru\033[0m  = Nilai V")

def simpan_ke_tsv(H, V, nama_file):
    """Menyimpan H dan V ke file TSV"""
    try:
        with open(nama_file, 'w', encoding='utf-8') as file:
            file.write("Tipe\tNilai1\tNilai2\tNilai3\tNilai4\tNilai5\tNilai6\tNilai7\n")
            
            # Tulis H
            h_line = "H"
            for nilai in H:
                h_line += f"\t{nilai}"
            # Tambah tab kosong jika kurang dari 7 elemen
            for _ in range(7 - len(H)):
                h_line += "\t"
            file.write(h_line + "\n")
            
            # Tulis V
            v_line = "V"
            for nilai in V:
                v_line += f"\t{nilai}"
            # Tambah tab kosong jika kurang dari 7 elemen
            for _ in range(7 - len(V)):
                v_line += "\t"
            file.write(v_line + "\n")
        
        return True
    except Exception as e:
        print(f"Error saat menyimpan file: {e}")
        return False

def main():
    print("=" * 60)
    print("     PROGRAM EKSTRAKSI NILAI H DAN V")
    print("=" * 60)
    
    while True:
        try:
            # Input nilai puncak
            puncak = int(input("\nMasukkan nilai puncak (1-91): "))
            
            # Buat segitiga
            segitiga = buat_segitiga(puncak)
            
            if segitiga is None:
                print("Error: Nilai puncak harus antara 1 dan 91")
                continue
            
            # Ekstrak H dan V
            H = ekstrak_H(segitiga)
            V = ekstrak_V(segitiga)
            
            # Tampilkan hasil
            print(f"\nHasil Ekstraksi untuk Puncak = {puncak}:")
            print(f"Nilai H: {H}")
            print(f"Nilai V: {V}")
            
            # Tampilkan segitiga dengan penanda
            tampilkan_segitiga_dengan_H_V(segitiga, H, V)
            
            # Tanya apakah ingin menyimpan ke file
            simpan = input("\nApakah ingin menyimpan H dan V ke file TSV? (y/n): ").lower()
            if simpan in ['y', 'ya', 'yes']:
                nama_file = input("Masukkan nama file (tanpa ekstensi): ").strip()
                if not nama_file:
                    nama_file = f"H_V_puncak_{puncak}"
                
                if not nama_file.endswith('.tsv'):
                    nama_file += '.tsv'
                
                if simpan_ke_tsv(H, V, nama_file):
                    print(f"✓ Nilai H dan V berhasil disimpan ke '{nama_file}'")
                else:
                    print("✗ Gagal menyimpan file")
            
            # Tanya apakah ingin melanjutkan
            lanjut = input("\nApakah ingin menganalisis puncak lain? (y/n): ").lower()
            if lanjut not in ['y', 'ya', 'yes']:
                print("Terima kasih telah menggunakan program ini!")
                break
                
        except ValueError:
            print("Error: Masukkan angka yang valid!")
        except KeyboardInterrupt:
            print("\n\nProgram dihentikan oleh pengguna")
            break

if __name__ == "__main__":
    main()
    