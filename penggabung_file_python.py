import os
from pathlib import Path

EXCLUDED_DIRS = {
    ".git",
    ".venv",
    "venv",
    "env",
    "ENV",
    "__pycache__",
    ".pytest_cache",
    ".mypy_cache",
    ".ruff_cache",
    "node_modules",
}


def gabungkan_file_python(
    folder_target: str = ".",
    nama_output: str = "gabungan_py.txt",
    sertakan_nomor_baris: bool = True,
) -> Path:
    base_dir = Path(folder_target).resolve()
    output_path = (base_dir / nama_output).resolve()

    py_files: list[Path] = []
    for root, dirs, files in os.walk(base_dir):
        # Cegah masuk ke folder yang dikecualikan
        dirs[:] = sorted(d for d in dirs if d not in EXCLUDED_DIRS)
        for filename in sorted(files):
            if filename.endswith(".py"):
                full_path = Path(root) / filename
                if full_path.resolve() != output_path:
                    py_files.append(full_path)

    py_files.sort(key=lambda p: str(p.relative_to(base_dir)).lower())

    lines_out: list[str] = [
        f"ROOT FOLDER : {base_dir}",
        f"TOTAL .PY   : {len(py_files)}",
        "=" * 80,
        "",
    ]

    for idx, py_file in enumerate(py_files, start=1):
        rel_path = py_file.relative_to(base_dir).as_posix()
        try:
            content = py_file.read_text(encoding="utf-8")
            encoding_note = "utf-8"
        except UnicodeDecodeError:
            content = py_file.read_text(encoding="cp1252", errors="replace")
            encoding_note = "cp1252 (fallback)"

        file_lines = content.splitlines()
        lines_out.append(f"[{idx}/{len(py_files)}] FILE: {rel_path}")
        lines_out.append(f"ENCODING: {encoding_note} | LINES: {len(file_lines)}")
        lines_out.append("-" * 80)

        if sertakan_nomor_baris:
            width = max(3, len(str(len(file_lines))))
            for line_no, line_text in enumerate(file_lines, start=1):
                lines_out.append(f"{line_no:>{width}} | {line_text}")
        else:
            lines_out.extend(file_lines)

        lines_out.append("")
        lines_out.append("=" * 80)
        lines_out.append("")

    output_path.write_text("\n".join(lines_out), encoding="utf-8")
    return output_path


if __name__ == "__main__":
    hasil = gabungkan_file_python(
        folder_target=".",
        nama_output="gabungan_py.txt",
        sertakan_nomor_baris=True,
    )
    print(f"Berhasil digabungkan ke: {hasil}")
    