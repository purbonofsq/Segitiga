#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Program Segitiga Pria - Output Excel (.xlsx) untuk Puncak 1-91
Update: 
- Ha-Hg diambil dari Baris 7 dengan urutan KANAN ke KIRI.
- Menambahkan catatan "Pengambilan dari Kanan ke Kiri" di sheet segitiga.
- Warna Ungu HANYA di posisi Ve.
- Tabel Ringkasan menggunakan Grid-line.
"""

import os
from datetime import datetime
from typing import List

try:
    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
    from openpyxl.utils import get_column_letter
except ImportError:
    print("❌ Library 'openpyxl' belum terinstall.")
    print("   Silakan jalankan: pip install openpyxl")
    exit(1)

# ============================================================
# LOGIKA MATEMATIKA SEGITIGA PRIA
# ============================================================
def get_val(base_val: int, n: int) -> int:
    """Menghitung nilai berdasarkan logika sirkular 1-91."""
    res = (base_val + n - 1) % 91
    return 91 if res == 0 else res

def get_base_value(row: int, col: int) -> int:
    """Menghitung nilai dasar (1-91) untuk posisi (row, col) pada segitiga sekuensial."""
    return (row * (row - 1)) // 2 + col

# Base values untuk posisi V (Diagonal)
V_BASES = [1, 5, 13, 25, 41, 61, 85]

# 🆕 Base values untuk posisi H (Baris 7), dibalik untuk pengambilan KANAN ke KIRI
# Sebelumnya: list(range(22, 29)) -> [22, 23, 24, 25, 26, 27, 28]
# Sekarang: [28, 27, 26, 25, 24, 23, 22]
H_BASES = list(range(28, 21, -1)) 

def get_Va_Vg(n: int) -> List[int]:
    return [get_val(v, n) for v in V_BASES]

def get_Ha_Hg(n: int) -> List[int]:
    return [get_val(h, n) for h in H_BASES]

def generate_triangle_data(n: int) -> List[List[int]]:
    triangle = []
    for row in range(1, 14):
        row_data = []
        for col in range(1, row + 1):
            base_val = get_base_value(row, col)
            row_data.append(get_val(base_val, n))
        triangle.append(row_data)
    return triangle

# ============================================================
# KONFIGURASI STYLE EXCEL
# ============================================================
TANGGAL_SEKARANG = datetime.now().strftime("%d/%m/%Y")
SIGNATURE_TEXT = f"BWHM21 | BN27. Depok, {TANGGAL_SEKARANG}"

# Warna Fill
WARON_MERAH = PatternFill(start_color="FF6B6B", end_color="FF6B6B", fill_type="solid")   # V (selain Ve)
WARON_BIRU = PatternFill(start_color="74C0FC", end_color="74C0FC", fill_type="solid")    # H
WARON_UNGU = PatternFill(start_color="9B59B6", end_color="9B59B6", fill_type="solid")    # KHUSUS Ve
WARON_NETRAL = PatternFill(start_color="F8F9FA", end_color="F8F9FA", fill_type="solid")  # Netral

# Font
FONT_ANGKA = Font(name='Arial', size=10, bold=True)
FONT_ANGKA_PUTIH = Font(name='Arial', size=10, bold=True, color='FFFFFF')
FONT_JUDUL = Font(name='Arial', size=12, bold=True)
FONT_SIGNATURE = Font(name='Arial', size=9, italic=True, color='808080')
FONT_CATATAN = Font(name='Arial', size=9, italic=True, color='666666')

# Alignment
ALIGN_CENTER = Alignment(horizontal='center', vertical='center')
ALIGN_RIGHT = Alignment(horizontal='right', vertical='center')
ALIGN_LEFT = Alignment(horizontal='left', vertical='center')

# Grid-line (Border) untuk Tabel Ringkasan
BORDER_THIN = Border(
    left=Side(style='thin', color='B0B0B0'),
    right=Side(style='thin', color='B0B0B0'),
    top=Side(style='thin', color='B0B0B0'),
    bottom=Side(style='thin', color='B0B0B0')
)

# ============================================================
# FUNGSI PEMBUAT SHEET EXCEL
# ============================================================
def buat_sheet_segitiga_pria(wb: Workbook, puncak: int, nama_sheet: str):
    """Membuat sheet visualisasi segitiga Pria untuk satu puncak."""
    ws = wb.create_sheet(title=nama_sheet)
    triangle = generate_triangle_data(puncak)
    
    Va_Vg = get_Va_Vg(puncak)
    Ha_Hg = get_Ha_Hg(puncak)
    ve_value = Va_Vg[4] # Nilai khusus untuk posisi Ve (index 4)

    ws.merge_cells('A1:P1')
    ws['A1'].value = f"Segitiga Pria - Puncak {puncak}"
    ws['A1'].font = FONT_JUDUL
    ws['A1'].alignment = ALIGN_CENTER

    for col_idx in range(1, 30):
        ws.column_dimensions[get_column_letter(col_idx)].width = 3.2
    for row_idx in range(1, 25):
        ws.row_dimensions[row_idx].height = 18

    START_ROW = 4
    MAX_BARIS = 13

    for i, baris in enumerate(triangle):
        offset_kiri = (MAX_BARIS - len(baris))
        for j, nilai in enumerate(baris):
            col_excel = offset_kiri + (j * 2) + 1
            row_excel = START_ROW + i

            cell = ws.cell(row=row_excel, column=col_excel, value=nilai)
            cell.alignment = ALIGN_CENTER
            cell.font = FONT_ANGKA

            # Logika Pewarnaan: Ungu HANYA untuk nilai Ve
            if nilai == ve_value:
                cell.fill = WARON_UNGU
                cell.font = FONT_ANGKA_PUTIH
            elif nilai in Va_Vg:
                cell.fill = WARON_MERAH
                cell.font = FONT_ANGKA_PUTIH
            elif nilai in Ha_Hg:
                cell.fill = WARON_BIRU
                cell.font = FONT_ANGKA_PUTIH
            else:
                cell.fill = WARON_NETRAL

    # Tabel Ringkasan di bawah segitiga
    TABEL_ROW = START_ROW + MAX_BARIS + 2
    ws[f'A{TABEL_ROW}'].value = f"Va-Vg (Vertikal): {Va_Vg}"
    ws[f'A{TABEL_ROW}'].font = Font(size=9, bold=True)
    
    # 🆕 Update teks Ha-Hg dan tambahkan catatan di samping
    ws[f'A{TABEL_ROW + 1}'].value = f"Ha-Hg (Horizontal): {Ha_Hg}"
    ws[f'A{TABEL_ROW + 1}'].font = Font(size=9, bold=True)
    
    cell_catatan = ws.cell(row=TABEL_ROW + 1, column=20, value="Pengambilan dari Kanan ke Kiri")
    cell_catatan.font = FONT_CATATAN
    cell_catatan.alignment = ALIGN_RIGHT

    # Signature
    sig_row = TABEL_ROW + 3
    cell_sig = ws.cell(row=sig_row, column=15, value=SIGNATURE_TEXT)
    cell_sig.font = FONT_SIGNATURE
    cell_sig.alignment = ALIGN_RIGHT

def buat_sheet_ringkasan_pria(wb: Workbook):
    """Membuat sheet ringkasan Va-Ha untuk Segitiga Pria (1-91) dengan Grid-line."""
    ws = wb.create_sheet(title="Ringkasan Segitiga Pria (1-91)", index=0)

    ws.merge_cells('A1:O1')
    ws['A1'].value = "📊 Ringkasan Segitiga Pria - Puncak 1-91"
    ws['A1'].font = Font(name='Arial', size=13, bold=True)
    ws['A1'].alignment = ALIGN_CENTER

    ws.merge_cells('A2:O2')
    ws['A2'].value = "Va-Vg : Nilai Vertikal| Ungu = Ve = Nilai Sumbu 5 | Ha-Hg: Nilai Horizontal"
    ws['A2'].font = Font(size=9, italic=True)
    ws['A2'].alignment = ALIGN_CENTER

    HEADER_ROW = 4
    headers = ["Puncak", "Va", "Vb", "Vc", "Vd", "Ve", "Vf", "Vg", 
               "Ha", "Hb", "Hc", "Hd", "He", "Hf", "Hg"]

    # Buat Header dengan Grid-line
    for k, h in enumerate(headers):
        cell = ws.cell(row=HEADER_ROW, column=k + 1, value=h)
        cell.alignment = ALIGN_CENTER
        cell.font = Font(bold=True, color="FFFFFF")
        cell.border = BORDER_THIN

        if k == 0:
            cell.fill = PatternFill(start_color="495057", end_color="495057", fill_type="solid")
        elif 1 <= k <= 7:
            cell.fill = PatternFill(start_color="C92A2A", end_color="C92A2A", fill_type="solid")
        else:
            cell.fill = PatternFill(start_color="1971C2", end_color="1971C2", fill_type="solid")

    # Buat Data dengan Grid-line
    for p in range(1, 92):
        row = HEADER_ROW + p
        Va_Vg = get_Va_Vg(p)
        Ha_Hg = get_Ha_Hg(p)
        data = [p] + Va_Vg + Ha_Hg

        for k, val in enumerate(data):
            cell = ws.cell(row=row, column=k + 1, value=val)
            cell.alignment = ALIGN_CENTER
            cell.font = Font(name='Arial', size=10, bold=True)
            cell.border = BORDER_THIN # Grid-line untuk setiap sel data

            if k == 0:
                cell.fill = PatternFill(start_color="FFE8CC", end_color="FFE8CC", fill_type="solid")
            elif 1 <= k <= 7:
                if k == 5: # Kolom Ve (index 5)
                    cell.fill = WARON_UNGU
                else:
                    cell.fill = WARON_MERAH
                cell.font = FONT_ANGKA_PUTIH
            else:
                cell.fill = WARON_BIRU
                cell.font = FONT_ANGKA_PUTIH

    # Legenda
    LEGENDA_ROW = HEADER_ROW + 93
    ws.merge_cells(f'A{LEGENDA_ROW}:O{LEGENDA_ROW}')
    ws[f'A{LEGENDA_ROW}'].value = "📌 Keterangan Warna:"
    ws[f'A{LEGENDA_ROW}'].font = Font(bold=True, size=11)

    ws[f'A{LEGENDA_ROW + 1}'].value = "🔴 Merah = Va-Vg (kecuali Ve)"
    ws[f'A{LEGENDA_ROW + 1}'].fill = WARON_MERAH
    ws[f'A{LEGENDA_ROW + 1}'].font = FONT_ANGKA_PUTIH

    ws[f'D{LEGENDA_ROW + 1}'].value = "🟣 Ungu = KHUSUS Posisi Ve"
    ws[f'D{LEGENDA_ROW + 1}'].fill = WARON_UNGU
    ws[f'D{LEGENDA_ROW + 1}'].font = FONT_ANGKA_PUTIH

    ws[f'G{LEGENDA_ROW + 1}'].value = "🔵 Biru = Ha-Hg (Kanan ke Kiri)"
    ws[f'G{LEGENDA_ROW + 1}'].fill = WARON_BIRU
    ws[f'G{LEGENDA_ROW + 1}'].font = FONT_ANGKA_PUTIH

    # Signature
    sig_row = LEGENDA_ROW + 3
    cell_sig = ws.cell(row=sig_row, column=15, value=SIGNATURE_TEXT)
    cell_sig.font = FONT_SIGNATURE
    cell_sig.alignment = ALIGN_RIGHT

    ws.column_dimensions['A'].width = 10
    for k in range(2, 16):
        ws.column_dimensions[get_column_letter(k)].width = 6

# ============================================================
# EKSPOR UTAMA
# ============================================================
def ekspor_segitiga_pria_1_91():
    filename = f"Segitiga_Pria_1-91_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
    wb = Workbook()
    if "Sheet" in wb.sheetnames:
        del wb["Sheet"]

    print(f"\n🔄 Membuat file Excel Segitiga Pria (1-91): {filename}")
    print(f"📝 Signature: '{SIGNATURE_TEXT}'")
    
    buat_sheet_ringkasan_pria(wb)
    print("   ✓ Sheet 'Ringkasan Pria (1-91)' selesai")

    for p in range(1, 92):
        nama_sheet = f"Pria_{p:02d}"
        buat_sheet_segitiga_pria(wb, p, nama_sheet)
        if p % 10 == 0 or p == 91:
            print(f"   ✓ Memproses Puncak {p}...")

    wb.save(filename)
    print(f"\n💾 File Excel berhasil disimpan: '{filename}'")
    print(f"   📂 Lokasi: {os.path.abspath(filename)}")

def main():
    print("=" * 60)
    print("   SEGITIGA PRIA - OUTPUT EXCEL (PUNCAK 1-91)")
    print("   Update: Ha-Hg diambil Kanan ke Kiri")
    print("=" * 60)
    ekspor_segitiga_pria_1_91()

if __name__ == "__main__":
    main()