# Buat paket ZIP siap-share untuk teman.
# Hanya menyalin file yang WAJIB untuk menjalankan project.
# Data pribadi (logs, profil Chrome, dashboard_state.json, screenshot,
# dump HTML/JSON, venv, build, dist, cache) TIDAK pernah ikut.

$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $MyInvocation.MyCommand.Path

$files = @(
    "prsocial_common.py",
    "bot_prsocial.py",
    "bot_tiktok.py",
    "bot_x.py",
    "dashboard.py",
    "dashboard_ui.html",
    "requirements.txt",
    "STEP_RUNNING.md",
    "README.md",
    "run_dashboard.bat",
    "run_bot.bat",
    "run_bot_tiktok.bat",
    "run_bot_x.bat",
    "start_chrome.bat",
    "Stop_All_PRSocial.bat",
    "Buat_Paket_Share.bat",
    "Buat_Paket_Share.ps1"
)

$out = Join-Path $root "PRSocial_Share.zip"
if (Test-Path $out) { Remove-Item $out -Force }

$stage = Join-Path $env:TEMP ("PRSocialShare_" + [guid]::NewGuid().ToString("N").Substring(0, 8))
$target = Join-Path $stage "PRSocial"
New-Item -ItemType Directory -Path $target -Force | Out-Null

$missing = @()
$copied = 0
foreach ($f in $files) {
    $src = Join-Path $root $f
    if (Test-Path $src) {
        Copy-Item $src -Destination $target -Force
        $copied++
    } else {
        $missing += $f
    }
}

Compress-Archive -Path $target -DestinationPath $out -CompressionLevel Optimal
Remove-Item $stage -Recurse -Force -ErrorAction SilentlyContinue

$sizeMb = [math]::Round((Get-Item $out).Length / 1MB, 2)
Write-Host ""
Write-Host "====================================================="
Write-Host "  PAKET SHARE SELESAI DIBUAT"
Write-Host "====================================================="
Write-Host "  File   : $out"
Write-Host "  Ukuran : $sizeMb MB"
Write-Host "  Jumlah : $copied file"
if ($missing.Count -gt 0) {
    Write-Host ""
    Write-Host "  [PERINGATAN] File berikut tidak ditemukan dan tidak ikut:"
    foreach ($m in $missing) { Write-Host ("   - " + $m) }
}
Write-Host ""
Write-Host "  Yang TIDAK ikut (data pribadi / tidak perlu):"
Write-Host "   logs, venv, build, dist, __pycache__, dashboard_state.json,"
Write-Host "   semua file .png / .html / .json hasil inspeksi."
Write-Host ""
Write-Host "  Kirim ZIP ini ke teman. Dia cukup:"
Write-Host "   1. Ekstrak ke C:\automation1"
Write-Host "   2. Buka STEP_RUNNING.md, ikuti Bagian 0."
Write-Host ""
