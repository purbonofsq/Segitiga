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

# --- FUNGSI YANG MENGHITUNG NILAI ASLI TIDAK BERUBAH ---
def ekstrak_V_asli(segitiga_HA): # Nama sementara untuk menghindari kebingungan
    """Mengekstrak 7 nilai dari posisi miring (dulu disebut H)"""
    if segitiga_HA is None:
        return []
    
    nilai_asli = []
    posisi_H = [(0,0), (2,1), (4,2), (6,3), (8,4), (10,5), (12,6)] # Posisi lama H
    
    for baris_idx, kolom_idx in posisi_H:
        if baris_idx < len(segitiga_HA) and kolom_idx < len(segitiga_HA[baris_idx]):
            nilai_asli.append(segitiga_HA[baris_idx][kolom_idx])
        else:
            nilai_asli.append(None)
    
    return nilai_asli

def ekstrak_H_asli(puncak): # Nama sementara untuk menghindari kebingungan
    """
    Mengekstrak 7 nilai dari baris ke-7 AB (dulu disebut V).
    Modifikasi: Sekarang berlaku untuk semua puncak 1-91.
    """
    if puncak < 1 or puncak > 91:
        return []

    HA = (puncak - 1) % 33 + 1
    AB = HA_TO_AB.get(HA)

    if AB is None:
        print(f"⚠️  Peringatan: Tidak ditemukan AB untuk HA = {HA}")
        return []

    segitiga_AB = buat_segitiga(AB)
    if segitiga_AB and len(segitiga_AB) > 6:
        return segitiga_AB[6][:7] # Baris ke-7 (indeks 6) adalah baris ke-7
    else:
        return []
# --- END FUNGSI YANG MENGHITUNG NILAI ASLI ---

# --- FUNGSI- FUNGSI DENGAN NAMA BARU SESUAI PERMINTAAN ANDA ---
def ekstrak_H(puncak):
    """Ekstrak nilai H (baru): Baris 7 dari AB (dulu disebut V_asli)"""
    return ekstrak_H_asli(puncak)

def ekstrak_V(segitiga_HA):
    """Ekstrak nilai V (baru): Posisi miring dari HA (dulu disebut H_asli)"""
    return ekstrak_V_asli(segitiga_HA)

# --- FUNGSI TAMBAHAN UNTUK TAMPILAN ---
def tampilkan_dua_segitiga(puncak):
    """Menampilkan 2 segitiga: HA (V saja - posisi miring) dan AB (H, yaitu baris 7)"""
    # Segitiga HA (utama)
    segitiga_HA = buat_segitiga(puncak)
    V = ekstrak_V(segitiga_HA) # Sekarang V adalah nilai dari posisi miring
    H = ekstrak_H(puncak)      # Sekarang H adalah nilai dari baris ke-7 AB

    # Posisi V dalam segitiga HA (dulu posisi H)
    posisi_V_HA = [(0,0), (2,1), (4,2), (6,3), (8,4), (10,5), (12,6)]
    
    print(f"\n{' ANALISIS PUNCAK ' + str(puncak) + ' ':=^70}")
    
    # Tampilkan segitiga HA dengan V saja (MERAH) - posisi miring
    print(f"\n1. SEGITIGA PUNCAK {puncak} (HA):")
    print("   Merah = Posisi V1-V7 (Pola Miring)")
    
    for i, baris in enumerate(segitiga_HA):
        spasi = "  " * (13 - i)
        print(spasi, end="")
        
        for j, bilangan in enumerate(baris):
            if (i, j) in posisi_V_HA:
                print(f"\033[91m{bilangan:2}\033[0m ", end="")  # Merah untuk V
            else:
                print(f"{bilangan:2} ", end="")
        print()
    
    # Tampilkan segitiga AB
    HA_yang_digunakan = (puncak - 1) % 33 + 1
    AB = HA_TO_AB.get(HA_yang_digunakan)
    
    if AB is None:
        print(f"\n❌ Error: Tidak ditemukan AB untuk HA = {HA_yang_digunakan}. Nilai H tidak dapat diambil.")
        return V, H

    segitiga_AB = buat_segitiga(AB)
    
    print(f"\n2. SEGITIGA PUNCAK {AB} (AB - Sumber Nilai H, berdasarkan HA siklus {HA_yang_digunakan}):")
    print("   Biru = Baris 7 (Sumber Nilai H - Horizontal)")
    
    # Tampilkan segitiga AB dengan baris 7 berwarna biru
    for i, baris in enumerate(segitiga_AB):
        spasi = "  " * (13 - i)
        print(spasi, end="")
        
        for j, bilangan in enumerate(baris):
            if i == 6:  # Baris ke-7 (indeks 6)
                print(f"\033[94m{bilangan:2}\033[0m ", end="")  # Biru
            else:
                print(f"{bilangan:2} ", end="")
        print()
    
    print(f"\n🔗 Hubungan: Nilai H untuk puncak {puncak} diambil dari Baris 7 segitiga puncak {AB}")
    print(f"   Nilai H{puncak} = {H}")
    
    return V, H

def tampilkan_tabel_H_V(V, H, puncak): # Urutan parameter: V dulu, H kedua
    """Menampilkan tabel nilai V dan H (nama berubah sesuai permintaan)"""
    print(f"\n{' TABEL NILAI V DAN H ':=^50}") # Judul tabel disesuaikan
    print(f"Untuk Nilai Puncak: {puncak}")
    
    # --- V (sekarang adalah nilai dari posisi miring di HA) ---
    print("\nNilai V (Pola Miring dari HA):")
    print("┌──────┬─────┬──────────────────────┐")
    print("│  V   │ Nilai │ Posisi dalam Segitiga │")
    print("├──────┼─────┼──────────────────────┤")
    posisi = ["Baris 1 Kolom 1", "Baris 3 Kolom 2", "Baris 5 Kolom 3", 
              "Baris 7 Kolom 4", "Baris 9 Kolom 5", "Baris 11 Kolom 6", 
              "Baris 13 Kolom 7"]
    
    for i in range(7):
        print(f"│  V{i+1}  │  {V[i]:2}  │ {posisi[i]:20} │")
    print("└──────┴─────┴──────────────────────┘")
    
    # --- H (sekarang adalah nilai dari baris ke-7 AB) ---
    print("\nNilai H (Horizontal / Baris 7 dari AB):")
    print("┌──────┬─────┐")
    print("│  H   │ Nilai │")
    print("├──────┼─────┤")
    for i in range(7):
        print(f"│  H{i+1}  │  {H[i]:2}  │")
    print("└──────┴─────┘")
    
    # --- Info Sumber ---
    HA_siklus = (puncak - 1) % 33 + 1
    AB_sumber = HA_TO_AB.get(HA_siklus)
    if AB_sumber:
        print(f"\n💡 Nilai H berasal dari Baris 7 segitiga puncak {AB_sumber}, yang dihubungkan dari HA siklus {HA_siklus}")


def main():
    print("=" * 70)
    print("     PROGRAM POLA SEGITIGA BILANGAN 1-91 (Dimodifikasi - H/V Ditukar)")
    print("     [HA: V (pola miring) | AB: H (baris 7)]")
    print("=" * 70)
    print("✨ Visualisasi 2 segitiga:")
    print("   • Segitiga HA: V1-V7 berwarna merah (Pola Miring)")
    print("   • Segitiga AB: Baris 7 (sumber H) berwarna biru")
    
    while True:
        try:
            puncak = int(input("\n🎯 Masukkan nilai puncak (1-91): "))
            
            if puncak < 1 or puncak > 91:
                print("❌ Error: Nilai puncak harus antara 1 dan 91")
                continue
            
            # Tampilkan 2 segitiga
            V, H = tampilkan_dua_segitiga(puncak) # Urutan output: V, H
            
            # Tampilkan tabel
            tampilkan_tabel_H_V(V, H, puncak) # Urutan parameter: V, H
            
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