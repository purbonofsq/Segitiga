@echo off
title Commit File Pakai AI Lokal
echo ==========================================
echo  COMMIT FILE PAKAI OPENCOMMIT + LM STUDIO
echo ==========================================
echo.

echo Mengatur konfigurasi OpenCommit ke LM Studio lokal...
call oco config set OCO_AI_PROVIDER=openai
call oco config set "OCO_API_URL=http://localhost:1234/v1"
call oco config set OCO_API_KEY=lm-studio
call oco config set OCO_MODEL=qwen2.5-coder-1.5b-instruct
echo.

echo File yang belum di-commit:
git status --short
echo.

set /p NAMA_FILE="Ketik nama file yang mau di-commit (contoh: *.py): "
echo.

echo Menambahkan %NAMA_FILE%...
git add "%NAMA_FILE%"
echo.

echo Meminta AI buatkan pesan commit...
call oco
echo.

echo Selesai!
pause
