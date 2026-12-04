#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Program Dua Jenis Segitiga Wanita - Versi Final
Notasi Konsisten:
  - H (Horizontal) = Baris ke-7 dari segitiga AB
  - V (Vertikal/Miring) = Pola diagonal dari segitiga HA
Dua Jenis:
  - HV: H dari HA, V dari AB  (nama jenis mengikuti sumber H)
  - VH: V dari HA, H dari AB  (nama jenis mengikuti sumber V)
"""

import csv
from datetime import datetime
from typing import List, Optional, Tuple

# ============================================================
# DATA KONSTAN
# ============================================================
# Urutan dasar U (untuk puncak = 1) - 91 elemen
U = [
    1, 2, 14, 3, 15, 26, 4, 16, 27, 37, 5, 17, 28, 38, 47, 6, 18, 29, 39, 48, 56,
    7, 19, 30, 40, 49, 57, 64, 8, 20, 31, 41, 50, 58, 65, 71, 9, 21, 32, 42, 51,
    59, 66, 72, 77, 10, 22, 33, 43, 52, 60, 67, 73, 78, 82, 11, 23, 34, 44, 53,
    61, 68, 74, 79, 83, 86, 12, 24, 35, 45, 54, 62, 69, 75, 80, 84, 87, 89, 13,
    25, 36, 46, 55, 63, 70, 76, 81, 85, 88, 90, 91
]

# Tabel HA -> AB (Angka Bawah) - Siklus 33
HA_TO_AB = {
    1: 1, 2: 2, 3: 23, 4: 32, 5: 3, 6: 24, 7: 33, 8: 4, 9: 25,
    10: 5, 11: 26, 12: 6, 13: 27, 14: 7, 15: 28, 16: 8, 17: 29,
    18: 9, 19: 30, 20: 10, 21: 31, 22: 11, 23: 12, 24: 13,
    25: 14, 26: 15, 27: 16, 28: 17, 29: 18, 30: 19, 31: 20,
    32: 21, 33: 22
}

# Posisi V (Pola Miring/Diagonal) dalam segitiga
POSISI_V_DIAGONAL = [(0, 0), (2, 1), (4, 2), (6, 3), (8, 4), (10, 5), (12, 6)]

# ANSI Color Codes
MERAH = "\033[91m"   # Untuk V (pola miring)
BIRU = "\033[94m"    # Untuk H (baris horizontal)
RESET = "\033[0m"


# ============================================================
# FUNGSI INTI
# ============================================================
def buat_segitiga(puncak: int) -> Optional[List[List[int]]]:
    """Membuat segitiga 13 baris berdasarkan rotasi array U."""
    if not (1 <= puncak <= 91):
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
        for _ in range(baris):
            bilangan_baris.append(S[pos])
            pos += 1
        segitiga.append(bilangan_baris)
    return segitiga


def dapatkan_AB(puncak: int) -> Optional[int]:
    """Menghitung AB berdasarkan siklus 33 dari puncak HA."""
    if not (1 <= puncak <= 91):
        return None
    HA_siklus = (puncak - 1) % 33 + 1
    return HA_TO_AB.get(HA_siklus)


def ekstrak_V_dari_segitiga(segitiga: Optional[List[List[int]]]) -> List[int]:
    """Ekstrak V (Pola Miring/Diagonal) dari segitiga."""
    if not segitiga:
        return []
    V = []
    for i, j in POSISI_V_DIAGONAL:
        if i < len(segitiga) and j < len(segitiga[i]):
            V.append(segitiga[i][j])
        else:
            V.append(None)
    return V


def ekstrak_H_dari_segitiga(segitiga: Optional[List[List[int]]]) -> List[int]:
    """Ekstrak H (Baris Horizontal ke-7) dari segitiga."""
    if not segitiga or len(segitiga) <= 6:
        return []
    return segitiga[6][:7]


def dapatkan_V(puncak: int) -> List[int]:
    """Ambil V dari segitiga HA (puncak asli)."""
    segitiga_HA = buat_segitiga(puncak)
    return ekstrak_V_dari_segitiga(segitiga_HA)


def dapatkan_H(puncak: int) -> List[int]:
    """Ambil H dari segitiga AB (hasil siklus HA_TO_AB)."""
    AB = dapatkan_AB(puncak)
    if AB is None:
        return []
    segitiga_AB = buat_segitiga(AB)
    return ekstrak_H_dari_segitiga(segitiga_AB)


# ============================================================
# FUNGSI TAMPILAN
# ============================================================
def tampilkan_segitiga(segitiga: List[List[int]], mode: str, label: str) -> None:
    """Menampilkan segitiga dengan highlight.
    mode: 'V' (diagonal merah) atau 'H' (baris 7 biru)
    """
    if not segitiga:
        print("  [Segitiga kosong]")
        return

    for i, baris in enumerate(segitiga):
        spasi = "  " * (13 - i)
        print(spasi, end="")
        for j, bilangan in enumerate(baris):
            if mode == 'V' and (i, j) in POSISI_V_DIAGONAL:
                print(f"{MERAH}{bilangan:2}{RESET} ", end="")
            elif mode == 'H' and i == 6:
                print(f"{BIRU}{bilangan:2}{RESET} ", end="")
            else:
                print(f"{bilangan:2} ", end="")
        print()


def tampilkan_segitigaWanitaHV(puncak: int) -> Tuple[List[int], List[int]]:
    """HV: H dari HA, V dari AB."""
    segitiga_HA = buat_segitiga(puncak)
    H = ekstrak_H_dari_segitiga(segitiga_HA)

    AB = dapatkan_AB(puncak)
    segitiga_AB = buat_segitiga(AB) if AB else None
    V = ekstrak_V_dari_segitiga(segitiga_AB) if segitiga_AB else []

    print(f"\n{' SEGITIGA WANITA HV - PUNCAK ' + str(puncak) + ' ':=^70}")
    print("✨ Pola: H dari HA (horizontal), V dari AB (vertikal/miring)")

    print(f"\n1. SEGITIGA PUNCAK {puncak} (HA - Sumber H):")
    print("   🔵 Biru = Baris 7 (Sumber Nilai H - Horizontal)")
    tampilkan_segitiga(segitiga_HA, 'H', 'HA')

    if segitiga_AB:
        print(f"\n2. SEGITIGA PUNCAK {AB} (AB - Sumber V):")
        print("   🔴 Merah = Posisi V1-V7 (Pola Miring/Vertikal)")
        tampilkan_segitiga(segitiga_AB, 'V', 'AB')
        print(f"\n🔗 Hubungan: H dari HA={puncak}, V dari AB={AB}")

    return H, V


def tampilkan_segitigaWanitaVH(puncak: int) -> Tuple[List[int], List[int]]:
    """VH: V dari HA, H dari AB."""
    segitiga_HA = buat_segitiga(puncak)
    V = ekstrak_V_dari_segitiga(segitiga_HA)

    AB = dapatkan_AB(puncak)
    segitiga_AB = buat_segitiga(AB) if AB else None
    H = ekstrak_H_dari_segitiga(segitiga_AB) if segitiga_AB else []

    print(f"\n{' SEGITIGA WANITA VH - PUNCAK ' + str(puncak) + ' ':=^70}")
    print("✨ Pola: V dari HA (vertikal/miring), H dari AB (horizontal)")

    print(f"\n1. SEGITIGA PUNCAK {puncak} (HA - Sumber V):")
    print("   🔴 Merah = Posisi V1-V7 (Pola Miring/Vertikal)")
    tampilkan_segitiga(segitiga_HA, 'V', 'HA')

    if segitiga_AB:
        print(f"\n2. SEGITIGA PUNCAK {AB} (AB - Sumber H):")
        print("   🔵 Biru = Baris 7 (Sumber Nilai H - Horizontal)")
        tampilkan_segitiga(segitiga_AB, 'H', 'AB')
        print(f"\n🔗 Hubungan: V dari HA={puncak}, H dari AB={AB}")

    return V, H


def tampilkan_perbandingan(puncak: int) -> Tuple[List[int], List[int], List[int], List[int]]:
    """Menampilkan perbandingan HV dan VH."""
    print(f"\n{' PERBANDINGAN DUA JENIS SEGITIGA ':=^70}")
    H_hv, V_hv = tampilkan_segitigaWanitaHV(puncak)
    print(f"\n{'=' * 70}")
    V_vh, H_vh = tampilkan_segitigaWanitaVH(puncak)

    print(f"\n{' TABEL NILAI H DAN V ':=^50}")
    print(f"Untuk Puncak {puncak}:")

    def cetak_tabel(judul, label1, data1, label2, data2):
        print(f"\n{judul}")
        print("┌──────┬─────┬─────┬─────┬─────┬─────┬─────┬─────┐")
        print(f"│ {label1:5}│ {label1}1  │ {label1}2  │ {label1}3  │ "
              f"{label1}4  │ {label1}5  │ {label1}6  │ {label1}7  │")
        print("├──────┼─────┼─────┼─────┼─────┼─────┼─────┼─────┤")
        print("│      │", end="")
        for x in data1:
            print(f"  {x:2} │", end="")
        print("\n└──────┴─────┴─────┴─────┴─────┴─────┴─────┴─────┘")

        print("┌──────┬─────┬─────┬─────┬─────┬─────┬─────┬─────┐")
        print(f"│ {label2:5}│ {label2}1  │ {label2}2  │ {label2}3  │ "
              f"{label2}4  │ {label2}5  │ {label2}6  │ {label2}7  │")
        print("├──────┼─────┼─────┼─────┼─────┼─────┼─────┼─────┤")
        print("│      │", end="")
        for x in data2:
            print(f"  {x:2} │", end="")
        print("\n└──────┴─────┴─────┴─────┴─────┴─────┴─────┴─────┘")

    cetak_tabel("SegitigaWanitaHV", "H", H_hv, "V", V_hv)
    cetak_tabel("SegitigaWanitaVH", "V", V_vh, "H", H_vh)

    print("\n┌─────────────────┬───────────────────┬───────────────────┐")
    print("│                 │ SegitigaWanitaHV  │ SegitigaWanitaVH  │")
    print("├─────────────────┼───────────────────┼───────────────────┤")
    print("│ Sumber H        │ Segitiga HA       │ Segitiga AB       │")
    print("│ Sumber V        │ Segitiga AB       │ Segitiga HA       │")
    print("└─────────────────┴───────────────────┴───────────────────┘")

    return H_hv, V_hv, V_vh, H_vh


# ============================================================
# FUNGSI EKSPOR CSV (FORMAT PDF)
# ============================================================
def cetak_pola_segitiga_1_33() -> None:
    """Ekspor pola segitiga puncak 1-33 ke CSV."""
    filename = f"SegitigaWanita_Pola_1_33_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
    with open(filename, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        for puncak in range(1, 34):
            segitiga = buat_segitiga(puncak)
            if segitiga:
                w.writerow([f"Pola Segitiga - Puncak {puncak}"])
                for baris in segitiga:
                    w.writerow(baris)
                w.writerow([])
    print(f"\n💾 Pola 1-33 disimpan ke '{filename}'")


def cetak_tabel_nilai_h_v() -> None:
    """
    Ekspor tabel nilai H dan V untuk puncak 1-33 ke CSV.
    Format sesuai PDF 'SegitigaWanita_Tabel_Nilai.pdf':
      - Tabel 1: Segitiga Wanita-Vertikal (V1-V7, H1-H7)
      - Tabel 2: Segitiga Wanita-Horizontal (H1-H7, V1-V7)
    """
    filename = f"SegitigaWanita_Tabel_Nilai_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
    with open(filename, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)

        # === TABEL 1: SEGITIGA WANITA - VERTIKAL ===
        w.writerow(["Tabel Nilai Segitiga Wanita- Vertikal"])
        w.writerow(["Nilai Puncak",
                    "V1", "V2", "V3", "V4", "V5", "V6", "V7",
                    "H1", "H2", "H3", "H4", "H5", "H6", "H7"])
        for p in range(1, 34):
            V = dapatkan_V(p)
            H = dapatkan_H(p)
            w.writerow([p] + V + H)

        w.writerow([])
        w.writerow(["Contoh Segitiga Wanita Vertikal"])
        w.writerow(["Lam", 23, 61, 35, 36, 26, 49, 52,
                    "nilai V1-V7 pada nilai puncak=23"])
        w.writerow([12, 9, 21, 32, 42, 51, 59, 66,
                    "nilai H1-H7 pada nilai puncak= 12"])

        w.writerow([])

        # === TABEL 2: SEGITIGA WANITA - HORIZONTAL ===
        w.writerow(["Tabel Nilai Segitiga Wanita-Horizontal"])
        w.writerow(["Nilai Puncak",
                    "H1", "H2", "H3", "H4", "H5", "H6", "H7",
                    "V1", "V2", "V3", "V4", "V5", "V6", "V7"])
        for p in range(1, 34):
            H = dapatkan_H(p)
            V = dapatkan_V(p)
            w.writerow([p] + H + V)

        w.writerow([])
        w.writerow(["Contoh Segitiga Wanita Horizontal"])
        w.writerow(["Lam", 89, 13, 25, 36, 46, 55, 63,
                    "nilai H1-H7 pada nilai puncak=23"])
        w.writerow([12, 6, 48, 64, 42, 11, 84, 27,
                    "nilai V1-V7 pada nilai puncak= 12"])

    print(f"\n💾 Tabel nilai H & V (1-33) disimpan ke '{filename}'")


def simpan_hasil_interaktif(puncak: int, H_hv, V_hv, V_vh, H_vh) -> None:
    """Simpan hasil analisis interaktif ke CSV."""
    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    filename = f"SegitigaWanita_Puncak_{puncak}_{datetime.now().strftime('%Y%m%d%H%M%S')}.csv"
    with open(filename, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow([f"Segitiga Wanita - Puncak {puncak}"])
        w.writerow(["Tanggal", ts])
        w.writerow([])
        w.writerow(["SEGITIGA WANITA HV"])
        w.writerow(["H (dari HA)"] + H_hv)
        w.writerow(["V (dari AB)"] + V_hv)
        w.writerow([])
        w.writerow(["SEGITIGA WANITA VH"])
        w.writerow(["V (dari HA)"] + V_vh)
        w.writerow(["H (dari AB)"] + H_vh)
    print(f"\n💾 Hasil disimpan ke '{filename}'")


# ============================================================
# MENU UTAMA
# ============================================================
def main() -> None:
    print("=" * 70)
    print("     PROGRAM DUA JENIS SEGITIGA WANITA (Notasi Konsisten)")
    print("     H = Horizontal (baris 7) | V = Vertikal/Miring (diagonal)")
    print("=" * 70)
    print("Pilih opsi:")
    print("  1. Cetak Pola Segitiga 1-33 → CSV")
    print("  2. Cetak Tabel Nilai H & V 1-33 → CSV (format PDF)")
    print("  3. Analisis Interaktif (puncak 1-91)")

    while True:
        try:
            pilihan = input("\nPilihan (1/2/3): ").strip()

            if pilihan == '1':
                cetak_pola_segitiga_1_33()
                break
            elif pilihan == '2':
                cetak_tabel_nilai_h_v()
                break
            elif pilihan == '3':
                while True:
                    try:
                        inp = input("\n🎯 Nilai puncak (1-91, atau 'q' kembali): ").strip()
                        if inp.lower() == 'q':
                            break

                        puncak = int(inp)
                        if not (1 <= puncak <= 91):
                            print("❌ Puncak harus 1-91")
                            continue

                        H_hv, V_hv, V_vh, H_vh = tampilkan_perbandingan(puncak)

                        if input("\n💾 Simpan ke CSV? (y/n): ").lower() in ['y', 'ya', 'yes']:
                            simpan_hasil_interaktif(puncak, H_hv, V_hv, V_vh, H_vh)

                        if input("\n🔄 Analisis puncak lain? (y/n): ").lower() not in ['y', 'ya', 'yes']:
                            print("\n🎉 Selesai!")
                            break
                    except ValueError:
                        print("❌ Masukkan angka valid!")
                    except KeyboardInterrupt:
                        print("\n⏹️ Dibatalkan")
                        break
                break
            else:
                print("❌ Pilihan tidak valid (1/2/3)")
        except KeyboardInterrupt:
            print("\n⏹️ Program dihentikan")
            break


if __name__ == "__main__":
    main()