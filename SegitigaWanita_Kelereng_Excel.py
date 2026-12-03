#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Program Segitiga Wanita - Output Excel (.xlsx)
Format: Angka membentuk pola segitiga + Sheet Ringkasan Warna
"""

import os
from datetime import datetime
from typing import List, Optional

try:
    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill, Alignment
    from openpyxl.utils import get_column_letter
except ImportError:
    print("❌ Library 'openpyxl' belum terinstall.")
    print("   Silakan jalankan: pip install openpyxl")
    exit(1)

# ============================================================
# DATA KONSTAN
# ============================================================
U = [
    1, 2, 14, 3, 15, 26, 4, 16, 27, 37, 5, 17, 28, 38, 47, 6, 18, 29, 39, 48, 56,
    7, 19, 30, 40, 49, 57, 64, 8, 20, 31, 41, 50, 58, 65, 71, 9, 21, 32, 42, 51,
    59, 66, 72, 77, 10, 22, 33, 43, 52, 60, 67, 73, 78, 82, 11, 23, 34, 44, 53,
    61, 68, 74, 79, 83, 86, 12, 24, 35, 45, 54, 62, 69, 75, 80, 84, 87, 89, 13,
    25, 36, 46, 55, 63, 70, 76, 81, 85, 88, 90, 91
]

HA_TO_AB = {
    1: 1, 2: 2, 3: 23, 4: 32, 5: 3, 6: 24, 7: 33, 8: 4, 9: 25,
    10: 5, 11: 26, 12: 6, 13: 27, 14: 7, 15: 28, 16: 8, 17: 29,
    18: 9, 19: 30, 20: 10, 21: 31, 22: 11, 23: 12, 24: 13,
    25: 14, 26: 15, 27: 16, 28: 17, 29: 18, 30: 19, 31: 20,
    32: 21, 33: 22
}

POSISI_V = [(0, 0), (2, 1), (4, 2), (6, 3), (8, 4), (10, 5), (12, 6)]

# ============================================================
# STYLE
# ============================================================
WARON_V = PatternFill(start_color="FF6B6B", end_color="FF6B6B", fill_type="solid")
WARON_H = PatternFill(start_color="74C0FC", end_color="74C0FC", fill_type="solid")
WARON_NETRAL = PatternFill(start_color="F8F9FA", end_color="F8F9FA", fill_type="solid")

FONT_ANGKA = Font(name='Arial', size=10, bold=True)
FONT_ANGKA_HIGHLIGHT = Font(name='Arial', size=10, bold=True, color='FFFFFF')
FONT_JUDUL = Font(name='Arial', size=12, bold=True)

ALIGN_CENTER = Alignment(horizontal='center', vertical='center')


# ============================================================
# FUNGSI INTI
# ============================================================
def buat_segitiga(puncak: int) -> Optional[List[List[int]]]:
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
    if not (1 <= puncak <= 91):
        return None
    HA_siklus = (puncak - 1) % 33 + 1
    return HA_TO_AB.get(HA_siklus)


def dapatkan_V(puncak: int) -> List[int]:
    """V = pola miring dari segitiga HA (puncak asli)."""
    segitiga_HA = buat_segitiga(puncak)
    if not segitiga_HA:
        return []
    return [segitiga_HA[i][j] for i, j in POSISI_V
            if i < len(segitiga_HA) and j < len(segitiga_HA[i])]


def dapatkan_H(puncak: int) -> List[int]:
    """H = baris ke-7 dari segitiga AB (hasil siklus)."""
    AB = dapatkan_AB(puncak)
    if AB is None:
        return []
    segitiga_AB = buat_segitiga(AB)
    if segitiga_AB and len(segitiga_AB) > 6:
        return segitiga_AB[6][:7]
    return []


# ============================================================
# FUNGSI SHEET: SEGITIGA ANGKA (sudah ada sebelumnya)
# ============================================================
def buat_sheet_segitiga_angka(wb: Workbook, puncak: int, nama_sheet: str):
    ws = wb.create_sheet(title=nama_sheet)
    segitiga = buat_segitiga(puncak)
    if not segitiga:
        return

    ws.merge_cells('A1:P1')
    ws['A1'].value = f"Segitiga Puncak {puncak}"
    ws['A1'].font = FONT_JUDUL
    ws['A1'].alignment = ALIGN_CENTER

    ws.merge_cells('A2:P2')
    AB = dapatkan_AB(puncak)
    ws['A2'].value = f"V (merah) = pola miring | H (biru) = baris 7 dari AB={AB}"
    ws['A2'].font = Font(size=9, italic=True)
    ws['A2'].alignment = ALIGN_CENTER

    for col_idx in range(1, 30):
        ws.column_dimensions[get_column_letter(col_idx)].width = 3.0
    for row_idx in range(1, 25):
        ws.row_dimensions[row_idx].height = 18

    START_ROW = 4
    MAX_BARIS = 13

    for i, baris in enumerate(segitiga):
        offset_kiri = (MAX_BARIS - len(baris))
        for j, nilai in enumerate(baris):
            col_excel = offset_kiri + (j * 2) + 1
            row_excel = START_ROW + i

            cell = ws.cell(row=row_excel, column=col_excel, value=nilai)
            cell.alignment = ALIGN_CENTER
            cell.font = FONT_ANGKA

            if (i, j) in POSISI_V:
                cell.fill = WARON_V
                cell.font = FONT_ANGKA_HIGHLIGHT
            elif i == 6:
                cell.fill = WARON_H
                cell.font = FONT_ANGKA_HIGHLIGHT
            else:
                cell.fill = WARON_NETRAL

    LEGENDA_ROW = START_ROW + MAX_BARIS + 1
    ws[f'A{LEGENDA_ROW}'].value = "Merah = V (pola miring)"
    ws[f'A{LEGENDA_ROW}'].font = FONT_ANGKA_HIGHLIGHT
    ws[f'A{LEGENDA_ROW}'].fill = WARON_V

    ws[f'D{LEGENDA_ROW}'].value = "Biru = H (baris 7)"
    ws[f'D{LEGENDA_ROW}'].font = FONT_ANGKA_HIGHLIGHT
    ws[f'D{LEGENDA_ROW}'].fill = WARON_H

    V = dapatkan_V(puncak)
    H = dapatkan_H(puncak)
    TABEL_ROW = LEGENDA_ROW + 2
    ws[f'A{TABEL_ROW}'].value = f"V: {V}"
    ws[f'A{TABEL_ROW}'].font = Font(size=9, bold=True)
    ws[f'A{TABEL_ROW + 1}'].value = f"H: {H}"
    ws[f'A{TABEL_ROW + 1}'].font = Font(size=9, bold=True)


# ============================================================
# FUNGSI SHEET: RINGKASAN (lama - hitam putih)
# ============================================================
def buat_sheet_ringkasan(wb: Workbook):
    ws = wb.create_sheet(title="Ringkasan", index=0)

    ws['A1'].value = "Tabel Nilai Segitiga Wanita (Puncak 1-33)"
    ws['A1'].font = FONT_JUDUL

    headers = ["Puncak"] + [f"V{i}" for i in range(1, 8)] + [f"H{i}" for i in range(1, 8)]
    for k, h in enumerate(headers):
        ws.cell(row=3, column=k + 1, value=h).font = Font(bold=True)

    for p in range(1, 34):
        V = dapatkan_V(p)
        H = dapatkan_H(p)
        data = [p] + V + H
        for k, val in enumerate(data):
            ws.cell(row=3 + p, column=k + 1, value=val)

    ws.column_dimensions['A'].width = 8
    for k in range(2, 16):
        ws.column_dimensions[get_column_letter(k)].width = 5


# ============================================================
# 🆕 FUNGSI SHEET BARU: RINGKASAN WARNA V-H
# ============================================================
def buat_sheet_ringkasan_warna(wb: Workbook):
    """
    Sheet baru: Tabel V1-V7 (MERAH) dan H1-H7 (BIRU) untuk puncak 1-33.
    Data murni diambil langsung dari segitiga HA dan AB.
    """
    ws = wb.create_sheet(title="Ringkasan Warna V-H")

    # --- Judul ---
    ws.merge_cells('A1:O1')
    ws['A1'].value = "📊 Ringkasan Nilai V (MERAH) & H (BIRU) - Puncak 1-33"
    ws['A1'].font = Font(name='Arial', size=13, bold=True)
    ws['A1'].alignment = ALIGN_CENTER

    ws.merge_cells('A2:O2')
    ws['A2'].value = ("V = Pola Miring dari Segitiga HA | H = Baris 7 dari Segitiga AB "
                      f"| Dibuat: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    ws['A2'].font = Font(size=9, italic=True)
    ws['A2'].alignment = ALIGN_CENTER

    # --- Header Tabel ---
    HEADER_ROW = 4
    headers = ["Puncak"] + [f"V{i}" for i in range(1, 8)] + [f"H{i}" for i in range(1, 8)]

    for k, h in enumerate(headers):
        cell = ws.cell(row=HEADER_ROW, column=k + 1, value=h)
        cell.alignment = ALIGN_CENTER
        cell.font = Font(bold=True, color="FFFFFF")

        # Warna header sesuai jenis
        if k == 0:
            cell.fill = PatternFill(start_color="495057", end_color="495057", fill_type="solid")
        elif 1 <= k <= 7:
            cell.fill = PatternFill(start_color="C92A2A", end_color="C92A2A", fill_type="solid")  # Merah gelap
        else:
            cell.fill = PatternFill(start_color="1971C2", end_color="1971C2", fill_type="solid")  # Biru gelap

    # --- Data: 33 baris puncak ---
    for p in range(1, 34):
        row = HEADER_ROW + p
        V = dapatkan_V(p)  # Murni dari segitiga HA
        H = dapatkan_H(p)  # Murni dari segitiga AB
        data = [p] + V + H

        for k, val in enumerate(data):
            cell = ws.cell(row=row, column=k + 1, value=val)
            cell.alignment = ALIGN_CENTER
            cell.font = Font(name='Arial', size=10, bold=True)

            if k == 0:
                # Kolom Puncak: background krem
                cell.fill = PatternFill(start_color="FFE8CC", end_color="FFE8CC", fill_type="solid")
                cell.font = Font(name='Arial', size=10, bold=True)
            elif 1 <= k <= 7:
                # V1-V7: MERAH (font putih agar kontras)
                cell.fill = WARON_V
                cell.font = FONT_ANGKA_HIGHLIGHT
            else:
                # H1-H7: BIRU (font putih agar kontras)
                cell.fill = WARON_H
                cell.font = FONT_ANGKA_HIGHLIGHT

    # --- Legenda di bawah tabel ---
    LEGENDA_ROW = HEADER_ROW + 35
    ws.merge_cells(f'A{LEGENDA_ROW}:O{LEGENDA_ROW}')
    ws[f'A{LEGENDA_ROW}'].value = "📌 Keterangan:"
    ws[f'A{LEGENDA_ROW}'].font = Font(bold=True, size=11)

    # Contoh V (merah)
    cell_v = ws.cell(row=LEGENDA_ROW + 1, column=1, value="● V1-V7 = Pola Miring dari Segitiga HA (MERAH)")
    cell_v.fill = WARON_V
    cell_v.font = FONT_ANGKA_HIGHLIGHT
    ws.merge_cells(f'A{LEGENDA_ROW + 1}:H{LEGENDA_ROW + 1}')

    # Contoh H (biru)
    cell_h = ws.cell(row=LEGENDA_ROW + 1, column=9, value="● H1-H7 = Baris 7 dari Segitiga AB (BIRU)")
    cell_h.fill = WARON_H
    cell_h.font = FONT_ANGKA_HIGHLIGHT
    ws.merge_cells(f'I{LEGENDA_ROW + 1}:O{LEGENDA_ROW + 1}')

    # --- Verifikasi data (contoh puncak 23 & 12 sesuai PDF) ---
    VERIF_ROW = LEGENDA_ROW + 3
    ws.merge_cells(f'A{VERIF_ROW}:O{VERIF_ROW}')
    ws[f'A{VERIF_ROW}'].value = "✅ Verifikasi (sesuai PDF):"
    ws[f'A{VERIF_ROW}'].font = Font(bold=True, size=11)

    # Puncak 23
    V23 = dapatkan_V(23)
    H23 = dapatkan_H(23)
    ws[f'A{VERIF_ROW + 1}'].value = f"Puncak 23 → V: {V23}"
    ws[f'A{VERIF_ROW + 1}'].font = Font(size=9, bold=True, color="C92A2A")
    ws[f'H{VERIF_ROW + 1}'].value = f"H: {H23}"
    ws[f'H{VERIF_ROW + 1}'].font = Font(size=9, bold=True, color="1971C2")

    # Puncak 12
    V12 = dapatkan_V(12)
    H12 = dapatkan_H(12)
    ws[f'A{VERIF_ROW + 2}'].value = f"Puncak 12 → V: {V12}"
    ws[f'A{VERIF_ROW + 2}'].font = Font(size=9, bold=True, color="C92A2A")
    ws[f'H{VERIF_ROW + 2}'].value = f"H: {H12}"
    ws[f'H{VERIF_ROW + 2}'].font = Font(size=9, bold=True, color="1971C2")

    # --- Lebar kolom ---
    ws.column_dimensions['A'].width = 10
    for k in range(2, 16):
        ws.column_dimensions[get_column_letter(k)].width = 6


# ============================================================
# FUNGSI EKSPOR
# ============================================================
def ekspor_1_33():
    """Ekspor 33 segitiga + 2 sheet ringkasan ke file Excel."""
    filename = f"Segitiga_Angka_1-33_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
    wb = Workbook()

    if "Sheet" in wb.sheetnames:
        del wb["Sheet"]

    print(f"\n🔄 Membuat file: {filename}")

    # Sheet 1: Ringkasan (hitam putih - lama)
    buat_sheet_ringkasan(wb)
    print("   ✓ Sheet 'Ringkasan' (hitam putih)")

    # Sheet 2: 🆕 Ringkasan Warna V-H (BARU)
    buat_sheet_ringkasan_warna(wb)
    print("   ✓ Sheet 'Ringkasan Warna V-H' (MERAH & BIRU)")

    # Sheet 3-35: 33 segitiga angka
    for p in range(1, 34):
        nama_sheet = f"Puncak_{p:02d}"
        buat_sheet_segitiga_angka(wb, p, nama_sheet)
        print(f"   ✓ Sheet '{nama_sheet}'")

    wb.save(filename)
    print(f"\n💾 File Excel: '{filename}'")
    print(f"   📂 Lokasi: {os.path.abspath(filename)}")
    return filename


def ekspor_puncak_tunggal(puncak: int):
    filename = f"Segitiga_Puncak_{puncak}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
    wb = Workbook()
    if "Sheet" in wb.sheetnames:
        del wb["Sheet"]

    buat_sheet_segitiga_angka(wb, puncak, f"Puncak_{puncak}")
    wb.save(filename)
    print(f"\n💾 File Excel: '{filename}'")
    return filename


def main():
    print("=" * 60)
    print("   SEGITIGA WANITA - OUTPUT EXCEL (ANGKA SEGITIGA)")
    print("   + Sheet Ringkasan Warna V-H (MERAH & BIRU)")
    print("=" * 60)
    print("\n1. Ekspor 33 Segitiga + 2 Sheet Ringkasan")
    print("2. Analisis 1 Puncak")
    print("3. Keluar")

    while True:
        try:
            pilihan = input("\nPilihan (1/2/3): ").strip()

            if pilihan == '1':
                ekspor_1_33()
                break
            elif pilihan == '2':
                while True:
                    inp = input("\nPuncak (1-91, 'q' kembali): ").strip()
                    if inp.lower() == 'q':
                        break
                    try:
                        p = int(inp)
                        if 1 <= p <= 91:
                            ekspor_puncak_tunggal(p)
                        else:
                            print("❌ Puncak harus 1-91")
                    except ValueError:
                        print("❌ Angka valid!")
                break
            elif pilihan == '3':
                print("\n👋 Selesai.")
                break
            else:
                print("❌ Pilihan tidak valid.")
        except KeyboardInterrupt:
            print("\n⏹️ Dibatalkan.")
            break


if __name__ == "__main__":
    main()