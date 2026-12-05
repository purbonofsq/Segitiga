#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Program Segitiga Wanita - Output Excel (.xlsx) untuk Puncak 1-91
Dengan Signature "BWHM21 | BN27. Depok, [Tanggal]" di setiap sheet.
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

# Posisi Va-Vg (Diagonal/Miring)
POSISI_VA_VG = [(0, 0), (2, 1), (4, 2), (6, 3), (8, 4), (10, 5), (12, 6)]

# Tanggal dinamis untuk signature
TANGGAL_SEKARANG = datetime.now().strftime("%d/%m/%Y")
SIGNATURE_TEXT = f"BWHM21 | BN27. Depok, {TANGGAL_SEKARANG}"

# ============================================================
# STYLE EXCEL
# ============================================================
WARON_MERAH = PatternFill(start_color="FF6B6B", end_color="FF6B6B", fill_type="solid")
WARON_BIRU = PatternFill(start_color="74C0FC", end_color="74C0FC", fill_type="solid")
WARON_NETRAL = PatternFill(start_color="F8F9FA", end_color="F8F9FA", fill_type="solid")

FONT_ANGKA = Font(name='Arial', size=10, bold=True)
FONT_ANGKA_PUTIH = Font(name='Arial', size=10, bold=True, color='FFFFFF')
FONT_JUDUL = Font(name='Arial', size=12, bold=True)
# 🆕 Style untuk Signature
FONT_SIGNATURE = Font(name='Arial', size=9, italic=True, color='808080') 
ALIGN_CENTER = Alignment(horizontal='center', vertical='center')
ALIGN_RIGHT = Alignment(horizontal='right', vertical='center')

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

def ekstrak_Va_Vg(segitiga: List[List[int]]) -> List[int]:
    """Mengambil nilai Va-Vg dari posisi diagonal pada segitiga."""
    if not segitiga:
        return []
    return [segitiga[i][j] for i, j in POSISI_VA_VG 
            if i < len(segitiga) and j < len(segitiga[i])]

def ekstrak_Ha_Hg(segitiga: List[List[int]]) -> List[int]:
    """Mengambil nilai Ha-Hg dari Baris ke-7 (index 6) pada segitiga."""
    if not segitiga or len(segitiga) <= 6:
        return []
    return segitiga[6][:7]

# ============================================================
# FUNGSI PEMBUAT SHEET EXCEL
# ============================================================
def buat_sheet_segitiga_angka(wb: Workbook, puncak: int, nama_sheet: str):
    """Membuat sheet visualisasi segitiga angka untuk satu puncak."""
    ws = wb.create_sheet(title=nama_sheet)
    segitiga = buat_segitiga(puncak)
    if not segitiga:
        return

    ws.merge_cells('A1:P1')
    ws['A1'].value = f"Segitiga Puncak {puncak}"
    ws['A1'].font = FONT_JUDUL
    ws['A1'].alignment = ALIGN_CENTER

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

            if (i, j) in POSISI_VA_VG:
                cell.fill = WARON_MERAH
                cell.font = FONT_ANGKA_PUTIH
            elif i == 6:  # Baris ke-7
                cell.fill = WARON_BIRU
                cell.font = FONT_ANGKA_PUTIH
            else:
                cell.fill = WARON_NETRAL

    Va_Vg = ekstrak_Va_Vg(segitiga)
    Ha_Hg = ekstrak_Ha_Hg(segitiga)
    TABEL_ROW = START_ROW + MAX_BARIS + 2
    ws[f'A{TABEL_ROW}'].value = f"Va-Vg: {Va_Vg}"
    ws[f'A{TABEL_ROW}'].font = Font(size=9, bold=True)
    ws[f'A{TABEL_ROW + 1}'].value = f"Ha-Hg: {Ha_Hg}"
    ws[f'A{TABEL_ROW + 1}'].font = Font(size=9, bold=True)

    # 🆕 Tambahkan Signature di pojok kanan bawah
    sig_row = TABEL_ROW + 3
    cell_sig = ws.cell(row=sig_row, column=15, value=SIGNATURE_TEXT)
    cell_sig.font = FONT_SIGNATURE
    cell_sig.alignment = ALIGN_RIGHT

def buat_sheet_ringkasan_Va_Ha(wb: Workbook):
    """
    Sheet Ringkasan Va-Ha untuk Puncak 1-91.
    """
    ws = wb.create_sheet(title="Ringkasan Va-Ha (1-91)")

    ws.merge_cells('A1:O1')
    ws['A1'].value = "📊 Ringkasan Nilai Segitiga WANITA - Puncak 1-91"
    ws['A1'].font = Font(name='Arial', size=13, bold=True)
    ws['A1'].alignment = ALIGN_CENTER

    ws.merge_cells('A2:O2')
    ws['A2'].value = "Va-Vg : Vertikal, Ve : Nilai Sumbu 5, Ha-Hg : Horizontal"
    ws['A2'].font = Font(size=9, italic=True)
    ws['A2'].alignment = ALIGN_CENTER

    HEADER_ROW = 4
    headers = ["Puncak", "Va", "Vb", "Vc", "Vd", "Ve", "Vf", "Vg", 
               "Ha", "Hb", "Hc", "Hd", "He", "Hf", "Hg"]

    for k, h in enumerate(headers):
        cell = ws.cell(row=HEADER_ROW, column=k + 1, value=h)
        cell.alignment = ALIGN_CENTER
        cell.font = Font(bold=True, color="FFFFFF")

        if k == 0:
            cell.fill = PatternFill(start_color="495057", end_color="495057", fill_type="solid")
        elif 1 <= k <= 7:
            cell.fill = PatternFill(start_color="C92A2A", end_color="C92A2A", fill_type="solid")
        else:
            cell.fill = PatternFill(start_color="1971C2", end_color="1971C2", fill_type="solid")

    for p in range(1, 92):
        row = HEADER_ROW + p
        segitiga = buat_segitiga(p)
        
        Va_Vg = ekstrak_Va_Vg(segitiga)
        Ha_Hg = ekstrak_Ha_Hg(segitiga)
        data = [p] + Va_Vg + Ha_Hg

        for k, val in enumerate(data):
            cell = ws.cell(row=row, column=k + 1, value=val)
            cell.alignment = ALIGN_CENTER
            cell.font = Font(name='Arial', size=10, bold=True)

            if k == 0:
                cell.fill = PatternFill(start_color="FFE8CC", end_color="FFE8CC", fill_type="solid")
            elif 1 <= k <= 7:
                cell.fill = WARON_MERAH
                cell.font = FONT_ANGKA_PUTIH
            else:
                cell.fill = WARON_BIRU
                cell.font = FONT_ANGKA_PUTIH

    LEGENDA_ROW = HEADER_ROW + 93
    ws.merge_cells(f'A{LEGENDA_ROW}:O{LEGENDA_ROW}')
    ws[f'A{LEGENDA_ROW}'].value = "📌 Keterangan:"
    ws[f'A{LEGENDA_ROW}'].font = Font(bold=True, size=11)

    cell_v = ws.cell(row=LEGENDA_ROW + 1, column=1, value="● Va-Vg = Posisi Vertikal (MERAH)")
    cell_v.fill = WARON_MERAH
    cell_v.font = FONT_ANGKA_PUTIH
    ws.merge_cells(f'A{LEGENDA_ROW + 1}:H{LEGENDA_ROW + 1}')

    cell_h = ws.cell(row=LEGENDA_ROW + 1, column=9, value="● Ha-Hg = Posisi Horizontal Baris ke-7 Segitiga (BIRU)")
    cell_h.fill = WARON_BIRU
    cell_h.font = FONT_ANGKA_PUTIH
    ws.merge_cells(f'I{LEGENDA_ROW + 1}:O{LEGENDA_ROW + 1}')

    VERIF_ROW = LEGENDA_ROW + 3
    ws.merge_cells(f'A{VERIF_ROW}:O{VERIF_ROW}')
    ws[f'A{VERIF_ROW}'].value = "✅ Verifikasi (Puncak 4):"
    ws[f'A{VERIF_ROW}'].font = Font(bold=True, size=11)

    segitiga_4 = buat_segitiga(4)
    V4 = ekstrak_Va_Vg(segitiga_4)
    H4 = ekstrak_Ha_Hg(segitiga_4)
    
    ws[f'A{VERIF_ROW + 1}'].value = f"Va-Vg: {V4}"
    ws[f'A{VERIF_ROW + 1}'].font = Font(size=9, bold=True, color="C92A2A")
    ws[f'H{VERIF_ROW + 1}'].value = f"Ha-Hg: {H4}"
    ws[f'H{VERIF_ROW + 1}'].font = Font(size=9, bold=True, color="1971C2")

    # 🆕 Tambahkan Signature di pojok kanan bawah sheet ringkasan
    sig_row = VERIF_ROW + 4
    cell_sig = ws.cell(row=sig_row, column=15, value=SIGNATURE_TEXT)
    cell_sig.font = FONT_SIGNATURE
    cell_sig.alignment = ALIGN_RIGHT

    ws.column_dimensions['A'].width = 10
    for k in range(2, 16):
        ws.column_dimensions[get_column_letter(k)].width = 6

# ============================================================
# EKSPOR UTAMA
# ============================================================
def ekspor_1_91():
    filename = f"Segitiga_WANITA_1-91_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
    wb = Workbook()
    if "Sheet" in wb.sheetnames:
        del wb["Sheet"]

    print(f"\n🔄 Membuat file Excel untuk Puncak 1-91: {filename}")
    print(f"📝 Signature yang digunakan: '{SIGNATURE_TEXT}'")
    
    buat_sheet_ringkasan_Va_Ha(wb)
    print("   ✓ Sheet 'Ringkasan Va-Ha (1-91)' selesai")

    for p in range(1, 92):
        nama_sheet = f"Puncak_{p:02d}"
        buat_sheet_segitiga_angka(wb, p, nama_sheet)
        if p % 10 == 0 or p == 91:
            print(f"   ✓ Memproses Puncak {p}...")

    wb.save(filename)
    print(f"\n💾 File Excel berhasil disimpan: '{filename}'")
    print(f"   📂 Lokasi: {os.path.abspath(filename)}")

def main():
    print("=" * 60)
    print("   SEGITIGA WANITA - OUTPUT EXCEL (PUNCAK 1-91)")
    print("   + Signature 'BWHM21 | BN27. Depok, [Tanggal]' di tiap sheet")
    print("=" * 60)
    ekspor_1_91()

if __name__ == "__main__":
    main()