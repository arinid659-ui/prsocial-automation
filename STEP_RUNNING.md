# Panduan Step-by-Step Menjalankan Project Bot PR.Social

Dokumen ini berisi langkah lengkap untuk menyiapkan, menginstal Selenium, menyiapkan ChromeDriver, login akun, hingga menjalankan bot otomasi **PR.Social** (`Instagram`, `TikTok`, dan `X`).

---

## 0. Persiapan Pertama Kali Setelah Download (PC Baru / Untuk Teman)

Bagian ini khusus untuk orang yang **baru pertama kali** menerima folder project ini. Ikuti berurutan dari atas ke bawah. Total waktu ±10–15 menit.

### 0.1 Yang Harus Diinstal (dan yang TIDAK perlu)

| Perangkat lunak | Versi | Wajib? | Keterangan |
|---|---|---|---|
| **Windows 10 / 11** | — | ✅ Wajib | Project memakai Chrome Remote Debugging, hanya jalan di Windows |
| **Python** | 3.10 – 3.12 (disarankan 3.11) | ✅ Wajib | <https://www.python.org/downloads/> — saat instal, **centang** `Add python.exe to PATH` |
| **Google Chrome** | Versi terbaru (auto-update) | ✅ Wajib | <https://www.google.com/chrome/> — dipakai sebagai browser bot |
| **Koneksi internet** | — | ✅ Wajib | Untuk `pip install`, mengunduh ChromeDriver, dan mengakses pr.social / Instagram / TikTok / X |
| **ChromeDriver** | — | ❌ **Tidak perlu** | Sudah otomatis dicari/diunduh oleh kode (`resolve_chromedriver()`) |
| **Node.js / npm** | — | ❌ Tidak perlu | Hanya dibutuhkan kalau nanti project dibungkus jadi aplikasi Electron |
| **Visual Studio Code** | — | ⬜ Opsional | Hanya untuk melihat/mengedit kode |
| **Akun PR.Social + IG + TikTok + X** | — | ✅ Wajib (milik user) | Login dilakukan sekali di jendela Chrome bot (lihat 0.7) |

### 0.2 Ekstrak Folder ke Lokasi yang Aman

Ekstrak file ZIP ke folder sederhana **tanpa spasi**, misal:

```
C:\automation1
```

**Hindari** menaruhnya di dalam `Program Files`, `C:\Windows`, atau folder yang tersinkron **OneDrive**. Windows membatasi penulisan file di folder-folder tersebut, sehingga `logs\` dan profil Chrome bisa gagal dibuat.

### 0.3 Buka Terminal di Folder Project

Buka **Command Prompt** (bukan PowerShell, agar perintah di panduan ini persis sama), lalu:

```cmd
cd /d C:\automation1
```

### 0.4 Cek Python Terpasang Benar

```cmd
python --version
where python
```

Yang benar: muncul `Python 3.11.x` (atau 3.10/3.12) **dan** path `python.exe` (bukan `WindowsApps\python.exe`).

- Jika muncul `Python was not found` atau malah membuka Microsoft Store:
  1. Instal ulang Python dari python.org, **centang** `Add python.exe to PATH`.
  2. Tutup lalu buka ulang Command Prompt, ulangi `python --version`.

### 0.5 Instal Dependency Python (satu perintah)

```cmd
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Perintah ini menginstal 2 library yang dipakai project:

| Library | Dipakai oleh | Fungsi |
|---|---|---|
| `selenium` | `prsocial_common.py`, ke-3 bot | Mengendalikan Chrome (klik, buka tab, dsb.) |
| `websocket-client` | `dashboard.py` | Membaca saldo wallet secara realtime di dashboard |

> Gunakan **`python -m pip`** (bukan `pip` langsung). Ini menghindari error `pip.exe` diblokir Windows Application Control / salah versi Python.

### 0.6 Verifikasi Instalasi (wajib, 1 perintah)

```cmd
python -c "import selenium, websocket; print('selenium', selenium.__version__); print('websocket-client', websocket.__version__)"
```

Harus keluar dua baris versi tanpa error. Contoh:

```
selenium 4.54.0
websocket-client 1.9.2
```

Jika muncul `ModuleNotFoundError`, berarti Python saat instal berbeda dengan Python saat menjalankan. Cek dengan `where python` lalu instal ulang memakai path lengkap, misalnya:
```cmd
"C:\Users\NAMA\AppData\Local\Programs\Python\Python311\python.exe" -m pip install -r requirements.txt
```

### 0.7 Jalankan Dashboard (cara termudah)

Double-click:

```
run_dashboard.bat
```

Yang terjadi:
1. Jendela hitam terbuka dan menjalankan `dashboard.py`.
2. Sekitar 1 detik kemudian, UI terbuka otomatis sebagai jendela aplikasi di `http://127.0.0.1:8765`.
3. Di UI, pilih port (mis. **9222**), lalu klik **Jalankan Port Terpilih**.
4. Bot akan membuka Chrome sendiri dengan profil khusus dan mulai bekerja.

> **Jangan tutup** jendela hitam tersebut selama bot berjalan — itu mesin dashboard-nya.
> Untuk menghentikan semuanya: double-click `Stop_All_PRSocial.bat`.

### 0.8 Login Sekali Saja (akun milik user)

Saat Chrome bot terbuka (profil baru, belum ada login), login manual **sekali** di jendela itu ke:

1. `https://pr.social` (akun PR.Social)
2. `https://www.instagram.com`
3. `https://www.tiktok.com`
4. `https://x.com` (dan pastikan akun X sudah ditautkan di profil PR.Social)

Setelah login, biarkan jendela Chrome terbuka dan klik **Jalankan Port Terpilih** lagi di dashboard. Sesi login tersimpan di folder profil, jadi tidak perlu login ulang di pemakaian berikutnya.

### 0.9 Membuat Paket Share (Otomatis, Data Pribadi Tidak Ikut)

> **Untuk Anda (pengirim):** jangan pernah mengirim folder project apa adanya (apalagi lewat WhatsApp/Drive). Folder ini berisi data pribadi Anda.

**Cara termudah:** double-click

```
Buat_Paket_Share.bat
```

Script akan membuat satu file `PRSocial_Share.zip` (±50 KB) berisi **hanya** file yang wajib untuk menjalankan project. Konfirmasi akhir di layar akan menampilkan nama file, ukuran, dan jumlah file. Kirim ZIP itu saja ke teman Anda.

**Isi paket (whitelist, tidak bisa "kemasukan" file lain):**

| Kategori | File |
|---|---|
| Program inti | `prsocial_common.py`, `bot_prsocial.py`, `bot_tiktok.py`, `bot_x.py`, `dashboard.py`, `dashboard_ui.html` |
| Konfigurasi | `requirements.txt` |
| Launcher | `run_dashboard.bat`, `run_bot.bat`, `run_bot_tiktok.bat`, `run_bot_x.bat`, `start_chrome.bat`, `Stop_All_PRSocial.bat` |
| Dokumentasi | `STEP_RUNNING.md`, `README.md` |
| Pembuat paket (agar teman bisa ikut membagikan) | `Buat_Paket_Share.bat`, `Buat_Paket_Share.ps1` |

**Yang TIDAK pernah ikut di-share** (data pribadi / tidak perlu):

| Jangan di-share | Alasan |
|---|---|
| `venv\` | Environment Python khusus PC Anda (~26 MB), harus dibuat ulang di PC teman |
| `build\`, `dist\`, `__pycache__\` | Hasil build & cache, akan dibuat ulang otomatis |
| `logs\` | Log percobaan Anda (~22 MB), teman Anda mulai dari kosong |
| `dashboard_state.json` | Menyimpan status port terakhir milik Anda |
| `*.png`, `*.html`, `*.json` hasil inspeksi (mis. `step1_instagram_clicked.png`, `page_source.html`, `tiktok_tasks.json`) | Screenshot/dump DOM untuk debugging, bukan bagian program |
| `run_5bots.bat`, `open_5chrome.bat`, `launch_desktop_app.vbs`, `PRSocial_Desktop_App.bat`, `Install_PRSocial_App.bat` | File-file ini **kosong (0 byte)** / menunjuk launcher kosong, jadi tidak berfungsi |
| Folder profil Chrome (`C:\ChromeProfile`, `C:\PRSocialAppProfile`) | Berisi sesi login akun Anda — **jangan pernah dibagikan** |

> File ZIP yang dihasilkan tetap menempel di folder project, tetapi tidak akan ikut ke paket berikutnya (karena hanya file whitelist yang disalin).

### 0.9b Jika Anda Mau Menyalin Manual (Tanpa Script)

Buat folder baru, lalu salin **hanya** file yang ada di tabel "Isi paket" pada 0.9. Jangan menyalin folder, hanya file.

> **Catatan:** `run_5bots.bat` dan `open_5chrome.bat` saat ini **kosong (0 byte)** sehingga tidak berfungsi. Untuk menjalankan sampai 5 akun sekaligus, gunakan dashboard (`run_dashboard.bat`) lalu jalankan beberapa port dari UI — bukan file tersebut.

### 0.10 Cek Cepat: Siap atau Belum?

| Pertanyaan | Kalau "Tidak" |
|---|---|
| `python --version` keluar 3.10+ ? | Instal Python, centang Add to PATH (0.4) |
| `python -m pip install -r requirements.txt` selesai tanpa error? | Cek internet / proxy, ulangi (0.5) |
| `python -c "import selenium, websocket"` tidak error? | Instal ulang dependency dengan Python yang benar (0.6) |
| `chrome.exe` ada? | Instal Google Chrome (0.1) |
| UI dashboard terbuka di `127.0.0.1:8765`? | Port 8765 dipakai program lain → jalankan `python dashboard.py --web-port 8766` |
| Chrome bot terbuka & bisa login? | Cek 0.8 dan bagian Troubleshooting (8) |

---

## 1. Ringkasan Project

Project ini mengotomatiskan tugas **"Ikuti di Instagram"**, **"Ikuti di TikTok"**, dan **"Ikuti di X"** di `https://pr.social/tasks` menggunakan **Python + Selenium** yang terhubung ke **Google Chrome** lokal melalui Remote Debugging (`port 9222` / `9223`) dengan profil terpisah (`C:\ChromeProfile`).

### File Utama
- `prsocial_common.py` — Modul logika bersama (multi-platform IG, TikTok, X, auto-switch, handler tugas aktif & slot penuh).
- `bot_prsocial.py` — Bot mulai dari **Ikuti di Instagram** (auto-switch ke TikTok & X).
- `bot_tiktok.py` — Bot mulai dari **Ikuti di TikTok** (auto-switch ke Instagram & X).
- `bot_x.py` — Bot mulai dari **Ikuti di X** (auto-switch ke Instagram & TikTok).
- `requirements.txt` — Daftar library Python (`selenium>=4.20.0`).
- `start_chrome.bat` — Membuka Chrome dengan port tertentu (default `9222`, bisa `start_chrome.bat 9223` .. `9226`).
- `open_5chrome.bat` — Membuka 5 jendela Chrome sekaligus untuk port `9222`–`9226`.
- `run_5bots.bat` — Menjalankan 5 terminal bot sekaligus untuk port `9222`–`9226`.
- `run_bot.bat` — Launcher Windows untuk `bot_prsocial.py`.
- `run_bot_tiktok.bat` — Launcher Windows untuk `bot_tiktok.py`.
- `run_bot_x.bat` — Launcher Windows untuk `bot_x.py`.

---

## 2. Prasyarat Sistem

1. **Windows** dengan **Google Chrome** terinstal di salah satu lokasi standar:
   - `C:\Program Files\Google\Chrome\Application\chrome.exe`
   - `C:\Program Files (x86)\Google\Chrome\Application\chrome.exe`
   - `%LOCALAPPDATA%\Google\Chrome\Application\chrome.exe`
2. **Python 3** (disarankan Python 3.10+). Cek di terminal (CMD / PowerShell):
   ```cmd
   python --version
   ```
3. **Koneksi Internet** untuk menginstal library `selenium`, mengunduh `chromedriver.exe`, dan mengakses `pr.social`, `instagram.com`, serta `tiktok.com`.

---

## 3. Langkah 1 — Masuk ke Folder Project & Download/Install Selenium

Buka **Command Prompt (CMD)** atau **PowerShell**, lalu masuk ke folder project:

```cmd
cd /d c:\automation1
```

Install seluruh library pada `requirements.txt` (`selenium` dan `websocket-client`):

```cmd
python -m pip install -r requirements.txt
```

> **Catatan:** Gunakan `python -m pip` (bukan `pip` langsung) untuk menghindari masalah PATH atau pemblokiran executable `pip.exe` pada Windows.

Verifikasi bahwa Selenium sudah terpasang:

```cmd
python -c "import selenium; print(selenium.__version__)"
```

Jika berhasil, akan muncul nomor versi Selenium (contoh: `4.54.0`).

---

## 4. Langkah 2 — Menyiapkan ChromeDriver

Bot menggunakan `Selenium 4` yang sudah dilengkapi **Selenium Manager** untuk mengunduh `chromedriver.exe` secara otomatis sesuai versi Google Chrome Anda.

Anda juga bisa memicu pengunduhan ChromeDriver terlebih dahulu dengan perintah:

```cmd
python -c "from selenium.webdriver.common.selenium_manager import SeleniumManager; print(SeleniumManager().binary_paths(['--browser', 'chrome']))"
```

File `chromedriver.exe` akan tersimpan di cache pengguna, misalnya:
`C:\Users\<NAMA_USER>\.cache\selenium\chromedriver\win64\<VERSI>\chromedriver.exe`

### Catatan Konfigurasi Path di Kode
Di dalam `bot_prsocial.py` dan `bot_tiktok.py` terdapat variabel:
```python
CHROMEDRIVER_PATH = r"C:\Users\HP\.cache\selenium\chromedriver\win64\158.0.8127.88\chromedriver.exe"
```
- Jika path tersebut tidak ada di komputer Anda, bot akan otomatis mengabaikannya dan memakai Selenium Manager (`service = None`).
- Agar lebih cepat saat startup (tanpa cek ulang), Anda bisa mengubah `CHROMEDRIVER_PATH` menjadi path `chromedriver.exe` hasil unduhan di komputer Anda.
- `run_bot.bat` dan `run_bot_tiktok.bat` sudah menggunakan `cd /d "%~dp0"` dan meneruskan argumen (`%*`), sehingga bisa langsung dijalankan dari folder project.

---

## 5. Langkah 3 — Membuka Chrome Khusus Bot & Login Akun

Bot menggunakan profil Chrome khusus di `C:\ChromeProfile` agar tidak bentrok dengan Chrome harian Anda.

1. Jalankan perintah berikut di terminal untuk membuka Chrome port `9222` (atau biarkan bot membukanya otomatis saat dijalankan):
   ```cmd
   "C:\Program Files\Google\Chrome\Application\chrome.exe" --remote-debugging-port=9222 --remote-allow-origins=* --user-data-dir="C:\ChromeProfile" "https://pr.social/tasks"
   ```
2. Di jendela Chrome yang terbuka, lakukan login satu kali ke:
   - **PR.Social** (`https://pr.social`)
   - **Instagram** (`https://www.instagram.com`)
   - **TikTok** (`https://www.tiktok.com`)
   - **X** (`https://x.com`) — *pastikan akun X juga sudah ditautkan di profil PR.Social.*
3. Sesi login akan tersimpan di `C:\ChromeProfile` sehingga pada pemakaian berikutnya tidak perlu login ulang selama sesi masih aktif.

---

## 6. Langkah 4 — Menjalankan Bot Step-by-Step

Pastikan Anda berada di direktori `c:\automation1`:

### A. Menjalankan Bot Instagram (Auto-Switch ke TikTok & X)
```cmd
python -u bot_prsocial.py
```
*(atau double-click `run_bot.bat`)*

Alur yang dijalankan `bot_prsocial.py`:
1. Mengecek port (`9222` default); jika belum aktif, otomatis membuka Chrome dengan profil `C:\ChromeProfile`.
2. Menghubungkan Selenium ke Chrome dan membersihkan tab selain `pr.social`.
3. Memastikan halaman berada di `https://pr.social/tasks` (menunggu jika masih di halaman login).
4. Memilih platform **Instagram** dan tugas **Ikuti di Instagram**.
5. Menangani otomatis kasus khusus:
   - Jika ada tugas aktif tertunda (`Anda masih memiliki tugas lain yang sedang dikerjakan`), bot menekan **`Buka tugas tersebut`** dan langsung melanjutkannya.
   - Jika kuota penuh (`Semua slot sudah terisi`), bot menekan **`Tugas berikutnya`** / **`Cari tugas lain`** tanpa refresh dan tanpa jeda 10 detik.
6. Membuka profil target (`a[data-go="do-open"]`), menekan **Follow / Ikuti**, menutup tab, lalu menekan **Periksa follow saya** dan **Tugas berikutnya**.
7. **Auto-Switch (`IG -> TikTok -> X`):** Jika tugas Instagram habis, bot langsung beralih ke **TikTok**, lalu ke **X** tanpa menunggu 10 detik. Jeda 10 detik hanya dijalankan jika **ketiga** platform sama-sama kosong. *(Gunakan `--no-switch` jika hanya ingin 1 platform.)*

### B. Menjalankan Bot TikTok (Auto-Switch ke Instagram & X)
```cmd
python -u bot_tiktok.py
```
*(atau double-click `run_bot_tiktok.bat`)*

Alur yang dijalankan `bot_tiktok.py` sudah disamakan dengan `bot_prsocial.py`:
1. Menghubungkan Selenium ke Chrome port target (`9222` default, atau `9223` untuk akun kedua) dan membersihkan tab ekstra.
2. Memilih platform **TikTok** dan tugas **Ikuti di TikTok**, termasuk menangani otomatis **`Buka tugas tersebut`** dan **`Tugas berikutnya`** saat slot penuh.
3. Membuka tautan profil TikTok (`a[data-go="do-open"]`), menekan tombol `Follow` sesuai username target, lalu menutup tab TikTok.
4. Kembali ke PR.Social, menekan **Periksa follow saya** dan **Tugas berikutnya**.
5. **Auto-Switch (`TikTok -> IG -> X`):** Jika tugas TikTok habis, bot langsung beralih ke **Instagram**, lalu ke **X** tanpa menunggu 10 detik (kecuali dengan `--no-switch`). Default `TOTAL_TUGAS = 10000`, jeda `4.5 - 8.0` detik.

### C. Menjalankan Bot X / Twitter (Auto-Switch ke Instagram & TikTok)
```cmd
python -u bot_x.py
```
*(atau double-click `run_bot_x.bat`)*

Alur yang dijalankan `bot_x.py`:
1. Menghubungkan Selenium ke Chrome port target (`9222` / `9223`) dan membersihkan tab ekstra.
2. Memilih platform **X (Twitter)** (`button.nrow[data-net="twitter"]`) dan tugas **Ikuti di X**, termasuk menangani otomatis **`Buka tugas tersebut`** dan **`Tugas berikutnya`** saat slot penuh.
3. Membuka profil X (`a[data-go="do-open"]`), menekan tombol Follow (`[data-testid$="-follow"]` di kolom utama profil X), lalu menutup tab X.
4. Kembali ke PR.Social, menekan **Periksa follow saya** dan **Tugas berikutnya**.
5. **Auto-Switch (`X -> IG -> TikTok`):** Jika tugas X habis, bot langsung beralih ke **Instagram** lalu **TikTok** tanpa menunggu 10 detik.

### Menghentikan Bot
Tekan **`Ctrl + C`** di jendela terminal kapan saja untuk menghentikan bot dengan aman.

---

## 7. Menjalankan Hingga 5 Akun / 5 Chrome Bersamaan (Port `9222` - `9226`)

Setiap akun **wajib** memakai **port berbeda** dan **folder profil Chrome (`--user-data-dir`) berbeda** agar tidak saling mengunci atau menimpa sesi login.

Bot `bot_prsocial.py`, `bot_tiktok.py`, dan `bot_x.py` mendukung argumen `--port`, `--profile`, `--total`, dan `--no-switch`:
- Port `9222` (Akun 1) -> profil otomatis `C:\ChromeProfile`
- Port `9223` (Akun 2) -> profil otomatis `C:\ChromeProfile_9223`
- Port `9224` (Akun 3) -> profil otomatis `C:\ChromeProfile_9224`
- Port `9225` (Akun 4) -> profil otomatis `C:\ChromeProfile_9225`
- Port `9226` (Akun 5) -> profil otomatis `C:\ChromeProfile_9226`

### Cara Cepat (Otomatis 5 Port Sekaligus)
1. **Buka semua 5 jendela Chrome sekaligus:** double-click `open_5chrome.bat` (atau jalankan `open_5chrome.bat` di CMD). Script akan otomatis melewati port yang sudah aktif.
2. **Login Akun 1 s/d 5** di masing-masing jendela Chrome ke PR.Social, Instagram, TikTok, dan X.
3. **Jalankan semua 5 bot sekaligus:** double-click `run_5bots.bat`, lalu pilih bot awal (`1` = `bot_prsocial.py`, `2` = `bot_tiktok.py`, `3` = `bot_x.py`).

### Cara Menjalankan Per Port (Manual)
Anda juga bisa membuka Chrome dan menjalankan bot satu per satu per port:

- **Port `9222` (Akun 1 — Profil `C:\ChromeProfile`):**
  ```cmd
  start_chrome.bat 9222
  python -u bot_prsocial.py --port 9222
  ```
- **Port `9223` (Akun 2 — Profil `C:\ChromeProfile_9223`):**
  ```cmd
  start_chrome.bat 9223
  python -u bot_prsocial.py --port 9223
  ```
- **Port `9224` (Akun 3 — Profil `C:\ChromeProfile_9224`):**
  ```cmd
  start_chrome.bat 9224
  python -u bot_prsocial.py --port 9224
  ```
- **Port `9225` (Akun 4 — Profil `C:\ChromeProfile_9225`):**
  ```cmd
  start_chrome.bat 9225
  python -u bot_prsocial.py --port 9225
  ```
- **Port `9226` (Akun 5 — Profil `C:\ChromeProfile_9226`):**
  ```cmd
  start_chrome.bat 9226
  python -u bot_prsocial.py --port 9226
  ```
*(Ganti `bot_prsocial.py` dengan `bot_tiktok.py` atau `bot_x.py` jika ingin memulai dari TikTok atau X pada port tersebut.)*

### Jika Ingin Menentukan Nama Folder Profil Sendiri
Anda juga bisa menulis `--profile` secara manual:
```cmd
python -u bot_prsocial.py --port 9224 --profile C:\ChromeProfile3
```

---

## 8. Troubleshooting

### 1. Error `[WinError 4551] An Application Control policy has blocked this file`
- **Penyebab:** Kebijakan keamanan Windows (**Smart App Control / Windows Application Control**) memblokir eksekusi `chromedriver.exe` (atau `pip.exe`).
- **Solusi:**
  - Untuk `pip`: gunakan `python -m pip ...` sebagai pengganti `pip ...`.
  - Untuk `chromedriver.exe`: gunakan `chromedriver.exe` yang sudah ditandatangani/diizinkan oleh kebijakan Windows Application Control di perangkat Anda, atau minta administrator/pengaturan keamanan Windows untuk mengizinkan file `chromedriver.exe` tersebut.

### 2. Error `ModuleNotFoundError: No module named 'selenium'`
- Pastikan Anda menjalankan `python -m pip install -r requirements.txt` menggunakan binary Python yang sama dengan yang dipakai saat menjalankan bot (`where python`).

### 3. Port `9222` Tidak Terhubung
- Pastikan tidak ada instance Chrome lain yang mengunci `C:\ChromeProfile` tanpa flag `--remote-debugging-port=9222`.
- Tutup jendela Chrome profil bot tersebut, lalu jalankan ulang bot.

### 4. Tugas Habis (`NO_TASKS`) atau Verifikasi Gagal
- Jika tugas Instagram, TikTok, dan X sama-sama habis sementara (atau dalam mode `--no-switch`), bot otomatis menunggu `10` detik lalu refresh halaman.
- Jika link profil rusak atau verifikasi gagal, `bot_prsocial.py` akan membatalkan tugas (`cancel`) agar tidak macet di tugas yang sama.
