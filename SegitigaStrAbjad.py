# Urutan dasar U (untuk puncak = 1)
U = [
    1, 2, 14, 3, 15, 26, 4, 16, 27, 37, 5, 17, 28, 38, 47, 6, 18, 29, 39, 48, 56, 
    7, 19, 30, 40, 49, 57, 64, 8, 20, 31, 41, 50, 58, 65, 71, 9, 21, 32, 42, 51, 
    59, 66, 72, 77, 10, 22, 33, 43, 52, 60, 67, 73, 78, 82, 11, 23, 34, 44, 53, 
    61, 68, 74, 79, 83, 86, 12, 24, 35, 45, 54, 62, 69, 75, 80, 84, 87, 89, 13, 
    25, 36, 46, 55, 63, 70, 76, 81, 85, 88, 90, 91
]

def buat_segitiga(puncak):
    # Validasi input
    if puncak < 1 or puncak > 91:
        print("Error: Nilai puncak harus antara 1 dan 91")
        return None
    
    # Cari indeks puncak di U
    try:
        idx = U.index(puncak)
    except ValueError:
        print("Error: Nilai puncak tidak valid")
        return None
    
    # Buat urutan siklik
    S = U[idx:] + U[:idx]
    
    # Isi segitiga
    segitiga = []
    pos = 0
    for baris in range(1, 14):
        bilangan_baris = []
        for k in range(baris):
            bilangan_baris.append(S[pos])
            pos += 1
        segitiga.append(bilangan_baris)
    
    return segitiga

def tampilkan_segitiga(segitiga):
    """Menampilkan segitiga dengan format rapi di layar"""
    if segitiga is None:
        return
    
    print(f"\n=== SEGITIGA DENGAN PUNCAK {segitiga[0][0]} ===")
    for i, baris in enumerate(segitiga):
        # Hitung spasi untuk perataan tengah
        spasi = "  " * (13 - i)
        print(spasi, end="")
        for bilangan in baris:
            print(f"{bilangan:2} ", end="")
        print()

def simpan_ke_tsv(segitiga, nama_file):
    """Menyimpan segitiga ke file TSV"""
    if segitiga is None:
        return False
    
    try:
        with open(nama_file, 'w', encoding='utf-8') as file:
            for baris in segitiga:
                # Konversi setiap bilangan ke string dan gabungkan dengan tab
                line = '\t'.join(map(str, baris))
                file.write(line + '\n')
        return True
    except Exception as e:
        print(f"Error saat menyimpan file: {e}")
        return False

def main():
    print("=" * 50)
    print("     PROGRAM SEGITIGA POLA BILANGAN 1-91")
    print("=" * 50)
    
    while True:
        try:
            # Input nilai puncak
            puncak = int(input("\nMasukkan nilai puncak (1-91): "))
            
            # Buat segitiga
            segitiga = buat_segitiga(puncak)
            
            if segitiga is None:
                continue
            
            # Tampilkan di layar
            tampilkan_segitiga(segitiga)
            
            # Tanya apakah ingin menyimpan ke file
            simpan = input("\nApakah ingin menyimpan ke file TSV? (y/n): ").lower()
            if simpan in ['y', 'ya', 'yes']:
                nama_file = input("Masukkan nama file (tanpa ekstensi): ").strip()
                if not nama_file:
                    nama_file = f"segitiga_puncak_{puncak}"
                
                if not nama_file.endswith('.tsv'):
                    nama_file += '.tsv'
                
                if simpan_ke_tsv(segitiga, nama_file):
                    print(f"✓ Segitiga berhasil disimpan ke '{nama_file}'")
                else:
                    print("✗ Gagal menyimpan file")
            
            # Tanya apakah ingin melanjutkan
            lanjut = input("\nApakah ingin membuat segitiga lagi? (y/n): ").lower()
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
    