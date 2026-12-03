def get_val(base_val, n):
    # Logika sirkular 1-91
    res = (base_val + n - 1) % 91
    return 91 if res == 0 else res

def generate_segitiga(n):
    v_bases = [1, 5, 13, 25, 41, 61, 85]
    h_bases = list(range(22, 29))
    
    v_set = {get_val(v, n) for v in v_bases}
    h_set = {get_val(h, n) for h in h_bases}
    
    print(f"\n--- Segitiga Puncak = {n} ---")
    print(f"H({n}) = {sorted(list(h_set))}")
    print(f"V({n}) = {[get_val(v, n) for v in v_bases]}")
    print("-" * 40)

    current_idx = 0
    # Total ada 13 baris untuk mencapai angka 91 (1+2+3...+13 = 91)
    for row in range(1, 14):
        row_values = []
        for _ in range(row):
            val = get_val(current_idx + 1, n)
            
            # Penandaan
            display = str(val)
            if val in v_set and val in h_set:
                display = f"[{display}]" # Perpotongan
            elif val in v_set:
                display = f"|{display}|" # Vertikal
            elif val in h_set:
                display = f"_{display}_" # Horizontal
                
            row_values.append(display.center(5))
            current_idx += 1
        
        # Cetak baris dengan padding spasi agar membentuk segitiga
        print("  " * (13 - row) + "".join(row_values))

# Input user
try:
    puncak = int(input("Masukkan Nilai Puncak: "))
    generate_segitiga(puncak)
except ValueError:
    print("Masukkan angka yang valid.")
