# Konsep perhitungan segitiga wanita sudah benar, namun ada kesalahan konsep penamaan dan pengambilan nilai H(orizontal) dan V(ertikal). Program ini sudah diperbaiki menjadi SegitigaWanitaHV-v11.py

# Urutan dasar U (untuk puncak = 1)
U = [
    1, 2, 14, 3, 15, 26, 4, 16, 27, 37, 5, 17, 28, 38, 47, 6, 18, 29, 39, 48, 56, 
    7, 19, 30, 40, 49, 57, 64, 8, 20, 31, 41, 50, 58, 65, 71, 9, 21, 32, 42, 51, 
    59, 66, 72, 77, 10, 22, 33, 43, 52, 60, 67, 73, 78, 82, 11, 23, 34, 44, 53, 
    61, 68, 74, 79, 83, 86, 12, 24, 35, 45, 54, 62, 69, 75, 80, 84, 87, 89, 13, 
    25, 36, 46, 55, 63, 70, 76, 81, 85, 88, 90, 91
]

# Tabel HA -> AB (Angka Bawah) - SAMA untuk kedua jenis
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

def ekstrak_H_dari_segitiga(segitiga):
    """Mengekstrak 7 nilai H dari segitiga (diagonal)"""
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

def ekstrak_V_dari_segitiga(segitiga):
    """Mengekstrak 7 nilai V dari segitiga (baris 7)"""
    if segitiga is None or len(segitiga) <= 6:
        return []
    
    return segitiga[6][:7]  # 7 elemen pertama baris ke-7

def tampilkan_segitigaWanitaHV(puncak):
    """Menampilkan SegitigaWanitaHV: H dari HA, V dari AB"""
    # Segitiga HA (sumber H)
    segitiga_HA = buat_segitiga(puncak)
    H = ekstrak_H_dari_segitiga(segitiga_HA)
    
    # Segitiga AB (sumber V)
    if 1 <= puncak <= 33:
        AB = HA_TO_AB[puncak]
        segitiga_AB = buat_segitiga(AB)
        V = ekstrak_V_dari_segitiga(segitiga_AB)
    else:
        V = []
        AB = None
    
    print(f"\n{' SEGITIGA WANITA HV - PUNCAK ' + str(puncak) + ' ':=^70}")
    print("✨ Pola: H dari Segitiga HA, V dari Segitiga AB")
    
    # 1. Segitiga HA (sumber H) - H berwarna merah
    print(f"\n1. SEGITIGA PUNCAK {puncak} (HA - Sumber H):")
    print("   \033[91mMerah\033[0m = Posisi H1-H7")
    
    for i, baris in enumerate(segitiga_HA):
        spasi = "  " * (13 - i)
        print(spasi, end="")
        
        for j, bilangan in enumerate(baris):
            if (i, j) in [(0,0), (2,1), (4,2), (6,3), (8,4), (10,5), (12,6)]:
                print(f"\033[91m{bilangan:2}\033[0m ", end="")  # Merah untuk H
            else:
                print(f"{bilangan:2} ", end="")
        print()
    
    # 2. Segitiga AB (sumber V) - baris 7 berwarna biru
    if segitiga_AB:
        print(f"\n2. SEGITIGA PUNCAK {AB} (AB - Sumber V):")
        print("   \033[94mBiru\033[0m = Baris 7 (Sumber Nilai V)")
        
        for i, baris in enumerate(segitiga_AB):
            spasi = "  " * (13 - i)
            print(spasi, end="")
            
            for j, bilangan in enumerate(baris):
                if i == 6:  # Baris ke-7
                    print(f"\033[94m{bilangan:2}\033[0m ", end="")  # Biru
                else:
                    print(f"{bilangan:2} ", end="")
            print()
        
        print(f"\n🔗 Hubungan: H dari segitiga {puncak}, V dari Baris 7 segitiga {AB}")
    
    return H, V

def tampilkan_segitigaWanitaVH(puncak):
    """Menampilkan SegitigaWanitaVH: V dari HA, H dari AB"""
    # Segitiga HA (sumber V)
    segitiga_HA = buat_segitiga(puncak)
    V = ekstrak_V_dari_segitiga(segitiga_HA)
    
    # Segitiga AB (sumber H)
    if 1 <= puncak <= 33:
        AB = HA_TO_AB[puncak]
        segitiga_AB = buat_segitiga(AB)
        H = ekstrak_H_dari_segitiga(segitiga_AB)
    else:
        H = []
        AB = None
    
    print(f"\n{' SEGITIGA WANITA VH - PUNCAK ' + str(puncak) + ' ':=^70}")
    print("✨ Pola: V dari Segitiga HA, H dari Segitiga AB")
    
    # 1. Segitiga HA (sumber V) - baris 7 berwarna biru
    print(f"\n1. SEGITIGA PUNCAK {puncak} (HA - Sumber V):")
    print("   \033[94mBiru\033[0m = Baris 7 (Sumber Nilai V)")
    
    for i, baris in enumerate(segitiga_HA):
        spasi = "  " * (13 - i)
        print(spasi, end="")
        
        for j, bilangan in enumerate(baris):
            if i == 6:  # Baris ke-7
                print(f"\033[94m{bilangan:2}\033[0m ", end="")  # Biru
            else:
                print(f"{bilangan:2} ", end="")
        print()
    
    # 2. Segitiga AB (sumber H) - H berwarna merah
    if segitiga_AB:
        print(f"\n2. SEGITIGA PUNCAK {AB} (AB - Sumber H):")
        print("   \033[91mMerah\033[0m = Posisi H1-H7")
        
        for i, baris in enumerate(segitiga_AB):
            spasi = "  " * (13 - i)
            print(spasi, end="")
            
            for j, bilangan in enumerate(baris):
                if (i, j) in [(0,0), (2,1), (4,2), (6,3), (8,4), (10,5), (12,6)]:
                    print(f"\033[91m{bilangan:2}\033[0m ", end="")  # Merah untuk H
                else:
                    print(f"{bilangan:2} ", end="")
            print()
        
        print(f"\n🔗 Hubungan: V dari segitiga {puncak}, H dari segitiga {AB}")
    
    return H, V

def tampilkan_perbandingan_kedua_jenis(puncak):
    """Menampilkan perbandingan kedua jenis segitiga"""
    print(f"\n{' PERBANDINGAN DUA JENIS SEGITIGA ':=^70}")
    
    # SegitigaWanitaHV
    H_hv, V_hv = tampilkan_segitigaWanitaHV(puncak)
    
    print(f"\n{'='*70}")
    
    # SegitigaWanitaVH  
    H_vh, V_vh = tampilkan_segitigaWanitaVH(puncak)
    
    # Tabel perbandingan
    print(f"\n{' PERBEDAAN NILAI H DAN V ':=^50}")
    print(f"Untuk Puncak {puncak}:")
    
    print("\n┌─────────────────┬───────────────────┬───────────────────┐")
    print("│                 │ SegitigaWanitaHV  │ SegitigaWanitaVH  │")
    print("├─────────────────┼───────────────────┼───────────────────┤")
    print("│ Sumber H        │ Segitiga HA       │ Segitiga AB       │")
    print("│ Sumber V        │ Segitiga AB       │ Segitiga HA       │")
    print("├─────────────────┼───────────────────┼───────────────────┤")
    
    print("│ Nilai H         │ ", end="")
    for h in H_hv:
        print(f"{h:2} ", end="")
    print(" │ ", end="")
    for h in H_vh:
        print(f"{h:2} ", end="")
    print(" │")
    
    print("│ Nilai V         │ ", end="")
    for v in V_hv:
        print(f"{v:2} ", end="")
    print(" │ ", end="")
    for v in V_vh:
        print(f"{v:2} ", end="")
    print(" │")
    
    print("└─────────────────┴───────────────────┴───────────────────┘")
    
    return H_hv, V_hv, H_vh, V_vh

def main():
    print("=" * 70)
    print("     PROGRAM DUA JENIS SEGITIGA WANITA")
    print("=" * 70)
    print("✨ Dua pola berbeda:")
    print("   1. \033[92mSegitigaWanitaHV\033[0m: H dari HA, V dari AB")
    print("   2. \033[93mSegitigaWanitaVH\033[0m: V dari HA, H dari AB")
    print("\n   \033[91mMerah\033[0m = Posisi H1-H7")
    print("   \033[94mBiru\033[0m = Baris 7 (sumber V)")
    
    while True:
        try:
            puncak = int(input("\n🎯 Masukkan nilai puncak (1-33 untuk pola lengkap): "))
            
            if puncak < 1 or puncak > 91:
                print("❌ Error: Nilai puncak harus antara 1 dan 91")
                continue
            
            # Tampilkan perbandingan kedua jenis
            H_hv, V_hv, H_vh, V_vh = tampilkan_perbandingan_kedua_jenis(puncak)
            
            # Opsi lanjut
            lanjut = input("\n🔄 Apakah ingin menganalisis puncak lain? (y/n): ").lower()
            if lanjut not in ['y', 'ya', 'yes']:
                print("\n🎉 Program selesai! Dua pola segitiga berhasil diimplementasikan!")
                print("   • SegitigaWanitaHV: H→HA, V→AB")
                print("   • SegitigaWanitaVH: V→HA, H→AB")
                print("   🎯✨")
                break
                
        except ValueError:
            print("❌ Error: Masukkan angka yang valid!")
        except KeyboardInterrupt:
            print("\n\n⏹️  Program dihentikan oleh pengguna")
            break

if __name__ == "__main__":
    main()