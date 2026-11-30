# Urutan dasar U (untuk puncak = 1)
U = [
    1, 2, 14, 3, 15, 26, 4, 16, 27, 37, 5, 17, 28, 38, 47, 6, 18, 29, 39, 48, 56, 
    7, 19, 30, 40, 49, 57, 64, 8, 20, 31, 41, 50, 58, 65, 71, 9, 21, 32, 42, 51, 
    59, 66, 72, 77, 10, 22, 33, 43, 52, 60, 67, 73, 78, 82, 11, 23, 34, 44, 53, 
    61, 68, 74, 79, 83, 86, 12, 24, 35, 45, 54, 62, 69, 75, 80, 84, 87, 89, 13, 
    25, 36, 46, 55, 63, 70, 76, 81, 85, 88, 90, 91
]

# Tabel HA -> AB (Angka Bawah)
HA_TO_AB = {
    1: 1, 2: 2, 3: 23, 4: 32, 5: 3, 6: 24, 7: 33, 8: 4, 9: 25,
    10: 5, 11: 26, 12: 6, 13: 27, 14: 7, 15: 28, 16: 8, 17: 29,
    18: 9, 19: 30, 20: 10, 21: 31, 22: 11, 23: 12, 24: 13,
    25: 14, 26: 15, 27: 16, 28: 17, 29: 18, 30: 19, 31: 20,
    32: 21, 33: 22
}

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
    """Mengekstrak 7 nilai H dari segitiga"""
    if segitiga is None:
        return []
    
    H = []
    posisi_H = [(0,0), (2,1), (4,2), (6,3), (8,4), (10,5), (12,6)]
    
    for baris_idx, kolom_idx in posisi_H:
        if baris_idx < len(segitiga) and kolom_idx < len(segitiga[baris_idx]):
            H.append(segitiga[baris_idx][kolom_idx])
        else:
            H.append(None)
    
    return H

def ekstrak_V(puncak):
    """
    Mengekstrak 7 nilai V berdasarkan pola AB.
    Modifikasi: Sekarang berlaku untuk semua puncak 1-91.
    """
    if puncak < 1 or puncak > 91:
        return []

    # Modifikasi: Hitung HA secara siklus dari 1-33
    HA = (puncak - 1) % 33 + 1

    # Ambil nilai AB dari tabel berdasarkan HA yang dihitung
    AB = HA_TO_AB.get(HA)

    # Jika HA tidak ditemukan di tabel (tidak seharusnya terjadi), kembalikan kosong
    if AB is None:
        print(f"⚠️  Peringatan: Tidak ditemukan AB untuk HA = {HA}")
        return []

    # Buat segitiga AB
    segitiga_AB = buat_segitiga(AB)
    if segitiga_AB and len(segitiga_AB) > 6:
        return segitiga_AB[6][:7]
    else:
        return []

def tampilkan_dua_segitiga(puncak):
    """Menampilkan 2 segitiga: HA (H saja) dan AB (baris 7 V)"""
    # Segitiga HA (utama)
    segitiga_HA = buat_segitiga(puncak)
    H = ekstrak_H(segitiga_HA)
    V = ekstrak_V(puncak)

    # Posisi H dalam segitiga HA
    posisi_H_HA = [(0,0), (2,1), (4,2), (6,3), (8,4), (10,5), (12,6)]
    
    print(f"\n{' ANALISIS PUNCAK ' + str(puncak) + ' ':=^70}")
    
    # Tampilkan segitiga HA dengan H saja (MERAH)
    print(f"\n1. SEGITIGA PUNCAK {puncak} (HA):")
    print("   Merah = Posisi H1-H7")
    
    for i, baris in enumerate(segitiga_HA):
        spasi = "  " * (13 - i)
        print(spasi, end="")
        
        for j, bilangan in enumerate(baris):
            if (i, j) in posisi_H_HA:
                print(f"\033[91m{bilangan:2}\033[0m ", end="")  # Merah untuk H
            else:
                print(f"{bilangan:2} ", end="")
        print()
    
    # --- Modifikasi: Selalu tampilkan segitiga AB ---
    # Hitung HA yang digunakan untuk mencari AB
    HA_yang_digunakan = (puncak - 1) % 33 + 1
    AB = HA_TO_AB.get(HA_yang_digunakan)
    
    if AB is None:
        print(f"\n❌ Error: Tidak ditemukan AB untuk HA = {HA_yang_digunakan}. Nilai V tidak dapat diambil.")
        return H, V

    segitiga_AB = buat_segitiga(AB)
    
    print(f"\n2. SEGITIGA PUNCAK {AB} (AB - Sumber Nilai V, berdasarkan HA siklus {HA_yang_digunakan}):")
    print("   Biru = Baris 7 (Sumber Nilai V)")
    
    # Tampilkan segitiga AB dengan baris 7 berwarna biru
    for i, baris in enumerate(segitiga_AB):
        spasi = "  " * (13 - i)
        print(spasi, end="")
        
        for j, bilangan in enumerate(baris):
            if i == 6:  # Baris ke-7
                print(f"\033[94m{bilangan:2}\033[0m ", end="")  # Biru
            else:
                print(f"{bilangan:2} ", end="")
        print()
    
    print(f"\n🔗 Hubungan: Nilai V untuk puncak {puncak} diambil dari Baris 7 segitiga puncak {AB}")
    print(f"   Nilai V{puncak} = {V}")
    
    return H, V

def tampilkan_tabel_H_V(H, V, puncak):
    """Menampilkan tabel nilai H dan V"""
    print(f"\n{' TABEL NILAI H DAN V ':=^50}")
    print(f"Untuk Nilai Puncak: {puncak}")
    
    print("\nNilai H (Horizontal):")
    print("┌──────┬─────┬──────────────────────┐")
    print("│  H   │ Nilai │ Posisi dalam Segitiga │")
    print("├──────┼─────┼──────────────────────┤")
    posisi = ["Baris 1 Kolom 1", "Baris 3 Kolom 2", "Baris 5 Kolom 3", 
              "Baris 7 Kolom 4", "Baris 9 Kolom 5", "Baris 11 Kolom 6", 
              "Baris 13 Kolom 7"]
    
    for i in range(7):
        print(f"│  H{i+1}  │  {H[i]:2}  │ {posisi[i]:20} │")
    print("└──────┴─────┴──────────────────────┘")
    
    print("\nNilai V (Vertikal):")
    print("┌──────┬─────┐")
    print("│  V   │ Nilai │")
    print("├──────┼─────┤")
    for i in range(7):
        print(f"│  V{i+1}  │  {V[i]:2}  │")
    print("└──────┴─────┘")
    
    # --- Modifikasi: Selalu tampilkan info sumber V ---
    HA_siklus = (puncak - 1) % 33 + 1
    AB_sumber = HA_TO_AB.get(HA_siklus)
    if AB_sumber:
        print(f"\n💡 Nilai V berasal dari Baris 7 segitiga puncak {AB_sumber}, yang dihubungkan dari HA siklus {HA_siklus}")


def main():
    print("=" * 70)
    print("     PROGRAM POLA SEGITIGA BILANGAN 1-91 (Dimodifikasi)")
    print("     [HA: H saja | AB: Baris 7 sumber V, berlaku untuk puncak > 33]")
    print("=" * 70)
    print("✨ Visualisasi 2 segitiga:")
    print("   • Segitiga HA: H1-H7 berwarna merah")
    print("   • Segitiga AB: Baris 7 (sumber V) berwarna biru")
    
    while True:
        try:
            puncak = int(input("\n🎯 Masukkan nilai puncak (1-91): "))
            
            if puncak < 1 or puncak > 91:
                print("❌ Error: Nilai puncak harus antara 1 dan 91")
                continue
            
            # Tampilkan 2 segitiga
            H, V = tampilkan_dua_segitiga(puncak)
            
            # Tampilkan tabel
            tampilkan_tabel_H_V(H, V, puncak)
            
            # Opsi lanjut
            lanjut = input("\n🔄 Apakah ingin menganalisis puncak lain? (y/n): ").lower()
            if lanjut not in ['y', 'ya', 'yes']:
                print("\n🎉 Program selesai! Pola berhasil dipecahkan! 🎯✨")
                break
                
        except ValueError:
            print("❌ Error: Masukkan angka yang valid!")
        except KeyboardInterrupt:
            print("\n\n⏹️  Program dihentikan oleh pengguna")
            break

if __name__ == "__main__":
    main()