# Program ini masih salah konsep perhitungan segitiga

import csv
from datetime import datetime

# --- Data Konstan ---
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
# --- END Data Konstan ---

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

# --- Fungsi Ekstraksi Baru untuk Puncak > 33 ---
def dapatkan_AB_dari_puncak(puncak):
    """Menghitung AB berdasarkan HA siklus (berlaku untuk puncak 1-91)"""
    if puncak < 1 or puncak > 91:
        return None
    HA_siklus = (puncak - 1) % 33 + 1
    return HA_TO_AB.get(HA_siklus)

# --- Fungsi Baru untuk Pilihan 1 ---
def cetak_pola_segitiga_1_33():
    """Mencetak pola segitiga untuk puncak 1-33 ke file CSV tanpa menampilkan di layar"""
    filename = f"SegitigaWanita_Pola_1_33_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
    
    with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.writer(csvfile)
        
        for puncak in range(1, 34):
            segitiga = buat_segitiga(puncak)
            if segitiga:
                writer.writerow([f"Pola Segitiga - Puncak {puncak}"])
                for baris in segitiga:
                    writer.writerow(baris)
                writer.writerow([]) # Baris kosong antar segitiga
    
    print(f"\n💾 Pola segitiga untuk puncak 1-33 telah disimpan ke '{filename}'")

# --- Fungsi Baru untuk Pilihan 2 ---
def cetak_tabel_nilai_huruf_angka():
    """Mencetak tabel nilai H dan V untuk puncak 1-33 ke file CSV"""
    filename = f"SegitigaWanita_Tabel_Nilai_1_33_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
    
    with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.writer(csvfile)
        
        # Tabel SegitigaWanitaHV
        writer.writerow(["Tabel Nilai Segitiga Wanita Horizontal-Vertikal"])
        writer.writerow(["Nilai Puncak","H1","H2","H3","H4","H5","H6","H7","V1","V2","V3","V4","V5","V6","V7"])
        for puncak in range(1, 34):
            segitiga_HA = buat_segitiga(puncak)
            H = ekstrak_H_dari_segitiga(segitiga_HA)
            AB = dapatkan_AB_dari_puncak(puncak)
            segitiga_AB = buat_segitiga(AB)
            V = ekstrak_V_dari_segitiga(segitiga_AB)
            writer.writerow([puncak] + H + V)
        
        writer.writerow([])
        writer.writerow(["HA","H1","H2","H3","H4","H5","H6","H7"])
        writer.writerow(["AB","V1","V2","V3","V4","V5","V6","V7"])
        writer.writerow([])
        
        # Tabel SegitigaWanitaVH
        writer.writerow(["Tabel Nilai Segitiga Wanita Vertikal-Horizontal"])
        writer.writerow(["Nilai Puncak","V1","V2","V3","V4","V5","V6","V7","H1","H2","H3","H4","H5","H6","H7"])
        for puncak in range(1, 34):
            segitiga_HA = buat_segitiga(puncak)
            V = ekstrak_V_dari_segitiga(segitiga_HA)
            AB = dapatkan_AB_dari_puncak(puncak)
            segitiga_AB = buat_segitiga(AB)
            H = ekstrak_H_dari_segitiga(segitiga_AB)
            writer.writerow([puncak] + V + H)
        
        writer.writerow([])
        writer.writerow(["HA","V1","V2","V3","V4","V5","V6","V7"])
        writer.writerow(["AB","H1","H2","H3","H4","H5","H6","H7"])
        
    print(f"\n💾 Tabel nilai untuk puncak 1-33 telah disimpan ke '{filename}'")


def tampilkan_segitigaWanitaHV(puncak):
    """Menampilkan SegitigaWanitaHV: H dari HA, V dari AB (dengan siklus)"""
    # Segitiga HA (sumber H)
    segitiga_HA = buat_segitiga(puncak)
    H = ekstrak_H_dari_segitiga(segitiga_HA)
    
    # Segitiga AB (sumber V) - Gunakan logika siklus
    AB = dapatkan_AB_dari_puncak(puncak)
    if AB is not None:
        segitiga_AB = buat_segitiga(AB)
        V = ekstrak_V_dari_segitiga(segitiga_AB)
    else:
        V = []
        AB = None
    
    print(f"\n{' SEGITIGA WANITA HV - PUNCAK ' + str(puncak) + ' ':=^70}")
    print("✨ Pola: H dari Segitiga HA, V dari Segitiga AB (siklus)")
    
    # 1. Segitiga HA (sumber H) - H berwarna merah
    print(f"\n1. SEGITIGA PUNCAK {puncak} (HA - Sumber H):")
    print("   Merah = Posisi H1-H7")
    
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
        print("   Biru = Baris 7 (Sumber Nilai V)")
        
        for i, baris in enumerate(segitiga_AB):
            spasi = "  " * (13 - i)
            print(spasi, end="")
            
            for j, bilangan in enumerate(baris):
                if i == 6:  # Baris ke-7
                    print(f"\033[94m{bilangan:2}\033[0m ", end="")  # Biru
                else:
                    print(f"{bilangan:2} ", end="")
            if j == len(baris) - 1: # Tambah newline di akhir baris
                print()
        
        print(f"\n🔗 Hubungan: H dari segitiga {puncak}, V dari Baris 7 segitiga {AB}")
    
    return H, V

def tampilkan_segitigaWanitaVH(puncak):
    """Menampilkan SegitigaWanitaVH: V dari HA, H dari AB (dengan siklus)"""
    # Segitiga HA (sumber V)
    segitiga_HA = buat_segitiga(puncak)
    V = ekstrak_V_dari_segitiga(segitiga_HA)
    
    # Segitiga AB (sumber H) - Gunakan logika siklus
    AB = dapatkan_AB_dari_puncak(puncak)
    if AB is not None:
        segitiga_AB = buat_segitiga(AB)
        H = ekstrak_H_dari_segitiga(segitiga_AB)
    else:
        H = []
        AB = None
    
    print(f"\n{' SEGITIGA WANITA VH - PUNCAK ' + str(puncak) + ' ':=^70}")
    print("✨ Pola: V dari Segitiga HA, H dari Segitiga AB (siklus)")
    
    # 1. Segitiga HA (sumber V) - baris 7 berwarna biru
    print(f"\n1. SEGITIGA PUNCAK {puncak} (HA - Sumber V):")
    print("   Biru = Baris 7 (Sumber Nilai V)")
    
    for i, baris in enumerate(segitiga_HA):
        spasi = "  " * (13 - i)
        print(spasi, end="")
        
        for j, bilangan in enumerate(baris):
            if i == 6:  # Baris ke-7
                print(f"\033[94m{bilangan:2}\033[0m ", end="")  # Biru
            else:
                print(f"{bilangan:2} ", end="")
            if j == len(baris) - 1: # Tambah newline di akhir baris
                print()
    
    # 2. Segitiga AB (sumber H) - H berwarna merah
    if segitiga_AB:
        print(f"\n2. SEGITIGA PUNCAK {AB} (AB - Sumber H):")
        print("   Merah = Posisi H1-H7")
        
        for i, baris in enumerate(segitiga_AB):
            spasi = "  " * (13 - i)
            print(spasi, end="")
            
            for j, bilangan in enumerate(baris):
                if (i, j) in [(0,0), (2,1), (4,2), (6,3), (8,4), (10,5), (12,6)]:
                    print(f"\033[91m{bilangan:2}\033[0m ", end="")  # Merah untuk H
                else:
                    print(f"{bilangan:2} ", end="")
            if j == len(baris) - 1: # Tambah newline di akhir baris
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
    
    # Tabel perbandingan (dimodifikasi sesuai permintaan)
    print(f"\n{' TABEL NILAI H DAN V ':=^50}")
    print(f"Untuk Puncak {puncak}:")

    print("\nSegitigaWanitaHV")
    print("┌──────┬─────┬─────┬─────┬─────┬─────┬─────┬─────┐")
    print("│ Nilai│ H1  │ H2  │ H3  │ H4  │ H5  │ H6  │ H7  │")
    print("├──────┼─────┼─────┼─────┼─────┼─────┼─────┼─────┤")
    print("│      │", end="")
    for h in H_hv:
        print(f"  {h:2} │", end="")
    print()
    print("└──────┴─────┴─────┴─────┴─────┴─────┴─────┴─────┘")

    print("\n┌──────┬─────┬─────┬─────┬─────┬─────┬─────┬─────┐")
    print("│ Nilai│ V1  │ V2  │ V3  │ V4  │ V5  │ V6  │ V7  │")
    print("├──────┼─────┼─────┼─────┼─────┼─────┼─────┼─────┤")
    print("│      │", end="")
    for v in V_hv:
        print(f"  {v:2} │", end="")
    print()
    print("└──────┴─────┴─────┴─────┴─────┴─────┴─────┴─────┘")


    print("\nSegitigaWanitaVH")
    print("┌──────┬─────┬─────┬─────┬─────┬─────┬─────┬─────┐")
    print("│ Nilai│ V1  │ V2  │ V3  │ V4  │ V5  │ V6  │ V7  │")
    print("├──────┼─────┼─────┼─────┼─────┼─────┼─────┼─────┤")
    print("│      │", end="")
    for v in V_vh:
        print(f"  {v:2} │", end="")
    print()
    print("└──────┴─────┴─────┴─────┴─────┴─────┴─────┴─────┘")

    print("\n┌──────┬─────┬─────┬─────┬─────┬─────┬─────┬─────┐")
    print("│ Nilai│ H1  │ H2  │ H3  │ H4  │ H5  │ H6  │ H7  │")
    print("├──────┼─────┼─────┼─────┼─────┼─────┼─────┼─────┤")
    print("│      │", end="")
    for h in H_vh:
        print(f"  {h:2} │", end="")
    print()
    print("└──────┴─────┴─────┴─────┴─────┴─────┴─────┴─────┘")


    print("\n┌─────────────────┬───────────────────┬───────────────────┐")
    print("│                 │ SegitigaWanitaHV  │ SegitigaWanitaVH  │")
    print("├─────────────────┼───────────────────┼───────────────────┤")
    print("│ Sumber H        │ Segitiga HA       │ Segitiga AB       │")
    print("│ Sumber V        │ Segitiga AB       │ Segitiga HA       │")
    print("└─────────────────┴───────────────────┴───────────────────┘")
    
    return H_hv, V_hv, H_vh, V_vh

# --- Fungsi Baru untuk Menyimpan ke CSV (Pilihan 3) ---
def simpan_ke_csv(puncak, H_hv, V_hv, H_vh, V_vh):
    """Menyimpan hasil analisis ke file CSV"""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    filename = f"SegitigaWanita_Puncak_{puncak}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
    
    with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.writer(csvfile)
        
        # Baris judul
        writer.writerow([f"Segitiga Wanita - Puncak {puncak}"])
        # Baris tanggal
        writer.writerow([f"Tanggal", timestamp])
        # Baris kosong
        writer.writerow([])
        
        # Bagian SegitigaWanitaHV
        writer.writerow([f"SEGITIGA WANITA HV"])
        # Nilai H
        writer.writerow(["H"] + H_hv)
        # Nilai V
        writer.writerow(["V"] + V_hv)
        # Baris kosong
        writer.writerow([])
        
        # Bagian SegitigaWanitaVH
        writer.writerow([f"SEGITIGA WANITA VH"])
        # Nilai V
        writer.writerow(["V"] + V_vh)
        # Nilai H
        writer.writerow(["H"] + H_vh)
        
    print(f"\n💾 Hasil untuk puncak {puncak} telah disimpan ke '{filename}'")

def main():
    print("=" * 70)
    print("     PROGRAM DUA JENIS SEGITIGA WANITA")
    print("=" * 70)
    print("Pilih salah satu opsi berikut:")
    print("1. Cetak Pola Segitiga Wanita 1-33 (ke file CSV)")
    print("2. Cetak Tabel Nilai HA dan AB dari SegitigaWanitaHV dan VH (ke file CSV)")
    print("3. Memasukkan nilai puncak (analisis interaktif)")
    
    while True:
        try:
            pilihan = int(input("\nMasukkan pilihan Anda (1/2/3): "))
            
            if pilihan == 1:
                cetak_pola_segitiga_1_33()
                break
            elif pilihan == 2:
                cetak_tabel_nilai_huruf_angka()
                break
            elif pilihan == 3:
                # --- Fungsi Lama ---
                print("\n✨ Dua pola berbeda (berlaku untuk puncak 1-91):")
                print("   1. SegitigaWanitaHV: H dari HA, V dari AB (siklus)")
                print("   2. SegitigaWanitaVH: V dari HA, H dari AB (siklus)")
                print("\n   Merah = Posisi H1-H7")
                print("   Biru = Baris 7 (sumber V)")
                
                while True:
                    try:
                        puncak = int(input("\n🎯 Masukkan nilai puncak (1-91): "))
                        
                        if puncak < 1 or puncak > 91:
                            print("❌ Error: Nilai puncak harus antara 1 dan 91")
                            continue
                        
                        # Tampilkan perbandingan kedua jenis
                        H_hv, V_hv, H_vh, V_vh = tampilkan_perbandingan_kedua_jenis(puncak)
                        
                        # Tanyakan apakah ingin menyimpan ke CSV
                        simpan_csv = input("\n💾 Apakah Anda ingin menyimpan hasil ke file CSV? (y/n): ").lower()
                        if simpan_csv in ['y', 'ya', 'yes']:
                            simpan_ke_csv(puncak, H_hv, V_hv, H_vh, V_vh)
                        
                        # Opsi lanjut
                        lanjut = input("\n🔄 Apakah ingin menganalisis puncak lain? (y/n): ").lower()
                        if lanjut not in ['y', 'ya', 'yes']:
                            print("\n🎉 Program selesai! Dua pola segitiga berhasil diimplementasikan!")
                            print("   • SegitigaWanitaHV: H→HA, V→AB (siklus)")
                            print("   • SegitigaWanitaVH: V→HA, H→AB (siklus)")
                            print("   🎯✨")
                            break
                            
                    except ValueError:
                        print("❌ Error: Masukkan angka yang valid!")
                    except KeyboardInterrupt:
                        print("\n\n⏹️  Program dihentikan oleh pengguna")
                        break
                break
            else:
                print("❌ Pilihan tidak valid. Silakan pilih 1, 2, atau 3.")
                continue
            
        except ValueError:
            print("❌ Error: Masukkan angka (1, 2, atau 3)!")
        except KeyboardInterrupt:
            print("\n\n⏹️  Program dihentikan oleh pengguna")
            break

if __name__ == "__main__":
    main()