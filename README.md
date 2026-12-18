# Panduan Bot Otomasi PR.Social Instagram (Python + Chrome Local)

## Cara Menjalankan

### Langkah 1: Jalankan Chrome dengan Port 9222
Pastikan Chrome dibuka dengan flag remote debugging. Cukup jalankan script launcher:
```cmd
d:\automation1\start_chrome.bat
```
*Catatan: File ini akan memastikan Google Chrome Anda berjalan dengan port debugging `9222` aktif dan membuka `https://pr.social/tasks`.*

### Langkah 2: Jalankan Bot Python
Buka terminal baru di folder `d:\automation1` dan jalankan:
```cmd
python bot_prsocial.py
```

Skrip akan secara otomatis:
1. Terhubung ke Chrome desktop lokal Anda.
2. Memilih tab PR.SOCIAL secara otomatis.
3. Memilih platform **Instagram**.
4. Memilih tugas **Ikuti di Instagram**.
5. Menekan tombol **Mulai**.
6. Membuka profil target dan menekan tombol **Follow** di Instagram.
7. Kembali ke tab PR.SOCIAL dan menekan tombol **Konfirmasi / Periksa**.
