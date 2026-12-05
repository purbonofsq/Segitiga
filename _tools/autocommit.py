import json
import subprocess
import urllib.error
import urllib.request

# ================= KONFIGURASI =================
LM_STUDIO_URL = "http://localhost:1234/v1/chat/completions"
MODEL_NAME = "qwen2.5-coder-1.5b-instruct"
MAX_DIFF_CHARS = 12000  # Batas karakter diff agar tidak melebihi context window
IGNORE_EXTS = (".xlsx", ".xls", ".csv", ".zip", ".exe")  # Ekstensi yang dilewati otomatis
# ===============================================


def run_git(args):
    """Menjalankan perintah git dan mengembalikan output teksnya."""
    res = subprocess.run(
        ["git"] + args,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    return res.returncode, res.stdout.strip(), res.stderr.strip()


def tanya_lm_studio(nama_file, diff_text):
    """Mengirim perubahan kode ke LM Studio untuk dibuatkan pesan commit."""
    if len(diff_text) > MAX_DIFF_CHARS:
        diff_text = diff_text[:MAX_DIFF_CHARS] + "\n... [diff dipotong karena terlalu panjang]"

    system_prompt = (
        "Kamu adalah asisten Git ahli. Buatkan pesan commit singkat dan jelas "
        "menggunakan standar Conventional Commits (contoh: feat:, fix:, refactor:, chore:). "
        "Tulis HANYA 1 baris pesan commit utama (maksimal 72 karakter) dalam bahasa Inggris "
        "atau Indonesia tanpa tanda kutip, tanpa markdown, dan tanpa penjelasan tambahan."
    )

    user_prompt = f"File: {nama_file}\nPerubahan kode (git diff):\n{diff_text}"

    payload = {
        "model": MODEL_NAME,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        "temperature": 0.2,
        "max_tokens": 100,
    }

    req = urllib.request.Request(
        LM_STUDIO_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
    )

    with urllib.request.urlopen(req, timeout=60) as resp:
        data = json.loads(resp.read().decode("utf-8"))
        pesan = data["choices"][0]["message"]["content"].strip()
        # Bersihkan jika AI masih membungkus dengan backtick atau tanda kutip
        return pesan.strip("`\"' \n")


def main():
    print("=================================================")
    print(" AUTO-COMMIT MURNI PYTHON + LM STUDIO (QWEN)")
    print("=================================================")

    # Bersihkan area staging lama
    run_git(["reset"])

    # Ambil daftar file yang berubah
    code, out, err = run_git(["status", "--porcelain"])
    if code != 0:
        print(f"Error Git: {err}")
        return

    baris_status = [b for b in out.splitlines() if b.strip()]
    if not baris_status:
        print("\nSemua file sudah bersih (tidak ada yang perlu di-commit).")
        return

    for baris in baris_status:
        # Ekstrak nama file dari output git status --porcelain
        nama_file = baris[3:].strip().strip('"')
        if " -> " in nama_file:
            nama_file = nama_file.split(" -> ")[-1].strip('"')

        # Otomatis lewati ekstensi file data/biner seperti Excel
        if nama_file.lower().endswith(IGNORE_EXTS):
            print(f"\n[DILEWATI OTOMATIS] {nama_file} (ekstensi diabaikan)")
            continue

        print("\n-------------------------------------------------")
        print(f"File: {nama_file}")
        pilih = input("Aksi: [Enter] Proses AI | [S] Skip | [Q] Keluar : ").strip().lower()

        if pilih == "q":
            print("Proses dihentikan.")
            break
        if pilih == "s":
            print(f"Melewati {nama_file}...")
            continue

        # Stage khusus 1 file ini
        run_git(["reset"])
        run_git(["add", nama_file])

        # Ambil diff perubahan untuk dikirim ke AI
        _, diff_text, _ = run_git(["diff", "--cached"])
        if not diff_text:
            diff_text = f"Menambahkan file baru atau file biner: {nama_file}"

        print("Meminta Qwen di LM Studio membuatkan pesan commit...")
        try:
            pesan_commit = tanya_lm_studio(nama_file, diff_text)
        except urllib.error.URLError:
            print("\n[GAGAL] Tidak bisa terhubung ke LM Studio!")
            print("Pastikan aplikasi LM Studio terbuka dan Local Server (port 1234) berstatus Running.")
            run_git(["reset"])
            break
        except Exception as e:
            print(f"\n[ERROR AI] {e}")
            run_git(["reset"])
            continue

        print(f"\nSaran pesan commit:\n  >> {pesan_commit}\n")
        konfirmasi = input("Simpan commit ini? [Enter/Y] Ya | [E] Edit manual | [N] Batal : ").strip().lower()

        if konfirmasi == "e":
            pesan_commit = input("Ketik pesan commit baru: ").strip()
            konfirmasi = "y"

        if konfirmasi in ("", "y"):
            c_code, c_out, c_err = run_git(["commit", "-m", pesan_commit])
            if c_code == 0:
                print(f"[BERHASIL] File {nama_file} telah di-commit!")
            else:
                print(f"[GAGAL COMMIT] {c_err}")
        else:
            run_git(["reset"])
            print(f"Commit untuk {nama_file} dibatalkan.")

    print("\n=================================================")
    print(" SELESAI!")
    print("=================================================")


if __name__ == "__main__":
    main()

