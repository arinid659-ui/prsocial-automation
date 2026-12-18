"""Helper bersama untuk bot PR.Social (Instagram, TikTok, & X) dengan auto-switch platform."""

import os
import re
import sys
import json
import time
import socket
import random
import hashlib
import argparse
import subprocess
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import (
    WebDriverException,
    TimeoutException,
    StaleElementReferenceException,
    ElementClickInterceptedException,
    MoveTargetOutOfBoundsException,
)

DEFAULT_PROFILE = r"C:\ChromeProfile"
DEFAULT_PORTS = [9222, 9223, 9224, 9225, 9226, 9227, 9228, 9229, 9230]
DEFAULT_WEB_PORT = 8765
# None = dicari otomatis oleh resolve_chromedriver() (env -> folder project -> cache Selenium).
DEFAULT_CHROMEDRIVER = None


def get_base_dir():
    """Folder kerja instance bot ini (mendukung mode script maupun executable)."""
    if getattr(sys, "frozen", False):
        return os.path.dirname(os.path.abspath(sys.executable))
    return os.path.dirname(os.path.abspath(__file__))


def load_instance_config(base_dir=None):
    """Baca instance_config.json milik folder ini jika ada."""
    root = base_dir or get_base_dir()
    cfg_path = os.path.join(root, "instance_config.json")
    if not os.path.isfile(cfg_path):
        return {}
    try:
        with open(cfg_path, "r", encoding="utf-8") as f:
            data = json.load(f)
        return data if isinstance(data, dict) else {}
    except Exception:
        return {}


def is_legacy_automation1(base_dir=None, cfg=None):
    """
    Pertahankan profil lama C:\\ChromeProfile* khusus untuk folder asli C:\\automation1.
    Folder hasil copy-paste ke lokasi lain otomatis memakai profil lokal di dalam foldernya sendiri.
    """
    root = os.path.normcase(os.path.abspath(base_dir or get_base_dir()))
    data = cfg if cfg is not None else load_instance_config(root)
    mode = str(data.get("profile_mode") or "").strip().lower()
    if mode == "portable":
        return False
    if mode == "legacy":
        return True
    legacy_dir = data.get("legacy_for_dir") or r"C:\automation1"
    return root == os.path.normcase(os.path.abspath(legacy_dir))


def get_instance_ports(base_dir=None):
    """Daftar port Chrome remote debugging milik folder ini."""
    cfg = load_instance_config(base_dir)
    raw = cfg.get("ports")
    if isinstance(raw, list) and raw:
        ports = []
        for item in raw:
            try:
                p = int(item)
                if 1024 <= p <= 65535 and p not in ports:
                    ports.append(p)
            except (TypeError, ValueError):
                pass
        if ports:
            return ports
    return list(DEFAULT_PORTS)


def get_web_port(base_dir=None):
    """Port Web UI dashboard milik folder ini."""
    cfg = load_instance_config(base_dir)
    try:
        p = int(cfg.get("web_port", DEFAULT_WEB_PORT))
        if 1024 <= p <= 65535:
            return p
    except (TypeError, ValueError):
        pass
    return DEFAULT_WEB_PORT


def get_instance_name(base_dir=None):
    """Nama singkat instance untuk judul UI dan identifikasi folder."""
    root = os.path.abspath(base_dir or get_base_dir())
    cfg = load_instance_config(root)
    name = str(cfg.get("instance_name") or "").strip()
    return name or os.path.basename(root) or "PRSocial"


def get_instance_id(base_dir=None):
    """Hash pendek unik per path folder untuk isolasi mutex dan nama file startup."""
    root = os.path.normcase(os.path.abspath(base_dir or get_base_dir()))
    return hashlib.sha1(root.encode("utf-8")).hexdigest()[:8]


def get_app_profile_dir(base_dir=None):
    """Folder profil jendela aplikasi desktop dashboard milik folder ini."""
    root = os.path.abspath(base_dir or get_base_dir())
    cfg = load_instance_config(root)
    if is_legacy_automation1(root, cfg):
        return r"C:\PRSocialAppProfile"
    return os.path.join(root, "profiles", "app_ui")

CHROME_BIN_CANDIDATES = (
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
)
CHROMEDRIVER_ENV_VARS = ("PRSOCIAL_CHROMEDRIVER", "CHROMEDRIVER_PATH")

PLATFORM_CONFIG = {
    "instagram": {
        "label": "Instagram",
        "task_title": "Ikuti di Instagram",
        "alt_titles": ("Ikuti di Instagram", "Follow on Instagram", "Ikuti Instagram", "Follow Instagram"),
        "domain": "instagram",
    },
    "tiktok": {
        "label": "TikTok",
        "task_title": "Ikuti di TikTok",
        "alt_titles": ("Ikuti di TikTok", "Follow on TikTok", "Ikuti TikTok", "Follow TikTok"),
        "domain": "tiktok",
    },
    "twitter": {
        "label": "X",
        "task_title": "Ikuti di X",
        "alt_titles": ("Ikuti di X", "Follow on X", "Ikuti X", "Follow X", "Ikuti di Twitter", "Follow on Twitter"),
        "domain": "x.com",
    },
}

DEFAULT_SEQUENCE = ("instagram", "tiktok", "twitter")


def detect_platform_from_url(url, default=None):
    """Deteksi platform dari URL target (instagram, tiktok, twitter/X)."""
    u = (url or "").lower()
    if "tiktok" in u:
        return "tiktok"
    if "instagram" in u:
        return "instagram"
    if "x.com/" in u or "twitter.com/" in u or u.endswith("x.com") or u.endswith("twitter.com"):
        return "twitter"
    return default


# =========================================================
# CHROME & WINDOW MANAGEMENT
# =========================================================
def find_chrome_binary():
    """Cari chrome.exe di lokasi instalasi standar Windows."""
    candidates = list(CHROME_BIN_CANDIDATES)
    local_appdata = os.environ.get("LOCALAPPDATA", "")
    if local_appdata:
        candidates.append(os.path.join(local_appdata, r"Google\Chrome\Application\chrome.exe"))
    return next((p for p in candidates if p and os.path.exists(p)), None)


def _file_version(path):
    """Ambil versi file Windows (mis. 158.0.8127.108) lewat version.dll."""
    if os.name != "nt" or not path or not os.path.exists(path):
        return None
    try:
        import ctypes
        from ctypes import wintypes

        ver = ctypes.windll.version
        ver.GetFileVersionInfoSizeW.argtypes = [wintypes.LPCWSTR, ctypes.POINTER(wintypes.DWORD)]
        ver.GetFileVersionInfoSizeW.restype = wintypes.DWORD
        ver.GetFileVersionInfoW.argtypes = [wintypes.LPCWSTR, wintypes.DWORD, wintypes.DWORD, ctypes.c_void_p]
        ver.GetFileVersionInfoW.restype = wintypes.BOOL
        ver.VerQueryValueW.argtypes = [
            ctypes.c_void_p,
            wintypes.LPCWSTR,
            ctypes.POINTER(ctypes.c_void_p),
            ctypes.POINTER(wintypes.UINT),
        ]
        ver.VerQueryValueW.restype = wintypes.BOOL

        size = ver.GetFileVersionInfoSizeW(path, None)
        if not size:
            return None
        buf = ctypes.create_string_buffer(size)
        if not ver.GetFileVersionInfoW(path, 0, size, buf):
            return None
        ptr = ctypes.c_void_p()
        length = wintypes.UINT()
        if not ver.VerQueryValueW(buf, "\\", ctypes.byref(ptr), ctypes.byref(length)) or not ptr:
            return None
        data = ctypes.cast(ptr, ctypes.POINTER(wintypes.DWORD))
        ms, ls = int(data[2]), int(data[3])  # dwFileVersionMS, dwFileVersionLS
        return f"{ms >> 16}.{ms & 0xFFFF}.{ls >> 16}.{ls & 0xFFFF}"
    except Exception:
        return None


def installed_chrome_version(chrome_bin=None):
    """Versi Google Chrome yang terpasang (dipakai untuk memilih ChromeDriver yang cocok)."""
    chrome_bin = chrome_bin or find_chrome_binary()
    version = _file_version(chrome_bin)
    if version:
        return version
    # Fallback: nama folder versi di dalam folder Application
    if chrome_bin:
        app_dir = os.path.dirname(chrome_bin)
        try:
            for name in os.listdir(app_dir):
                if name.count(".") == 3 and all(p.isdigit() for p in name.split(".")):
                    return name
        except OSError:
            pass
    return None


def _version_tuple(text):
    parts = []
    for chunk in str(text or "").split("."):
        digits = "".join(ch for ch in chunk if ch.isdigit())
        parts.append(int(digits) if digits else 0)
    while len(parts) < 4:
        parts.append(0)
    return tuple(parts[:4])


def _cached_chromedrivers():
    """Kumpulkan semua chromedriver.exe di cache Selenium, beserta versi folder-nya."""
    home = os.path.expanduser("~")
    roots = [
        os.path.join(home, ".cache", "selenium", "chromedriver"),
        os.path.join(os.environ.get("LOCALAPPDATA", ""), "selenium", "chromedriver"),
    ]
    found = []
    for root in roots:
        if not root or not os.path.isdir(root):
            continue
        for dirpath, _dirnames, filenames in os.walk(root):
            for filename in filenames:
                if filename.lower() in ("chromedriver.exe", "chromedriver"):
                    found.append((os.path.basename(dirpath), os.path.join(dirpath, filename)))
    return found


def resolve_chromedriver(log=None):
    """
    Tentukan chromedriver.exe tanpa bergantung pada Selenium Manager.

    Urutan: env PRSOCIAL_CHROMEDRIVER/CHROMEDRIVER_PATH -> chromedriver.exe di folder project
    -> cache Selenium yang versi major-nya cocok dengan Chrome terpasang -> Selenium Manager (None).
    """
    def _log(msg):
        if log:
            log(msg)

    for var in CHROMEDRIVER_ENV_VARS:
        value = os.environ.get(var)
        if value and os.path.exists(value):
            _log(f"[OK] ChromeDriver dari environment {var}: {value}")
            return value

    local_driver = os.path.join(os.path.dirname(os.path.abspath(__file__)), "chromedriver.exe")
    if os.path.exists(local_driver):
        _log(f"[OK] ChromeDriver dari folder project: {local_driver}")
        return local_driver

    chrome_version = installed_chrome_version()
    candidates = _cached_chromedrivers()
    if not candidates:
        return None

    chrome_major = _version_tuple(chrome_version)[0] if chrome_version else None

    def rank(item):
        version, _path = item
        parsed = _version_tuple(version)
        if chrome_version and version == chrome_version:
            score = 3
        elif chrome_major is not None and parsed[0] == chrome_major:
            score = 2
        elif chrome_major is None:
            score = 1
        else:
            score = 0
        return (score, parsed)

    version, path = max(candidates, key=rank)
    score = rank((version, path))[0]
    if score == 3:
        _log(f"[OK] ChromeDriver cache (versi sama dengan Chrome {chrome_version}): {path}")
        return path
    if score == 2:
        _log(f"[OK] ChromeDriver cache (major sama, Chrome {chrome_version}): {path}")
        return path
    if score == 1 and not chrome_version:
        _log(f"[OK] ChromeDriver cache (versi Chrome tidak terdeteksi): {path}")
        return path
    _log(
        f"[WARNING] ChromeDriver di cache ({version}) tidak cocok dengan Chrome {chrome_version} "
        f"({path}). Mencoba Selenium Manager..."
    )
    return None


def is_port_listening(port=9222):
    """Cek apakah Chrome sudah mendengarkan di port tertentu."""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(1.0)
        return s.connect_ex(("127.0.0.1", port)) == 0


def resolve_profile_dir(port, profile=None, default_profile=None, base_dir=None):
    """Tentukan folder profil Chrome: C:\\ChromeProfile* untuk C:\\automation1, atau <folder>\\profiles\\port_<port> untuk folder lain."""
    if profile:
        return profile
    root = os.path.abspath(base_dir or get_base_dir())
    if is_legacy_automation1(root):
        base_default = default_profile or DEFAULT_PROFILE
        return base_default if port == 9222 else rf"C:\ChromeProfile_{port}"
    return os.path.join(root, "profiles", f"port_{port}")


def parse_bot_args(description, default_port=None, default_profile=None, default_total=10000):
    """Parse argumen CLI standar untuk seluruh bot PR.Social."""
    if default_port is None:
        default_port = get_instance_ports()[0]
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument("--port", type=int, default=default_port, help=f"Port Chrome Remote Debugging (default: {default_port})")
    parser.add_argument("--profile", type=str, default=None, help="Folder user-data-dir Chrome (default: otomatis per port)")
    parser.add_argument("--total", type=int, default=default_total, help=f"Maksimal siklus tugas (default: {default_total})")
    parser.add_argument("--no-switch", action="store_true", help="Matikan auto-switch ke platform lain saat tugas habis")
    args = parser.parse_args()
    args.profile = resolve_profile_dir(args.port, args.profile, default_profile=default_profile)
    return args


def ensure_persistent_chrome_prefs(profile_dir):
    """
    Pastikan pengaturan Chrome tidak menghapus cookie/sesi saat keluar atau restart:
    - restore_on_startup = 1 (pertahankan session cookies)
    - default_content_setting_values.cookies = 1 (izinkan semua cookie, tidak hapus saat tutup)
    - cookie_controls_mode = 0 (izinkan cookie login lintas domain/OAuth)
    - exit_type = Normal (hindari dialog crash & reset sesi)
    - background_mode.enabled = False (hindari proses nyangkut mengunci file Cookies)
    """
    default_dir = os.path.join(profile_dir, "Default")
    prefs_path = os.path.join(default_dir, "Preferences")
    os.makedirs(default_dir, exist_ok=True)
    data = {}
    if os.path.isfile(prefs_path):
        try:
            with open(prefs_path, "r", encoding="utf-8") as f:
                loaded = json.load(f)
            if isinstance(loaded, dict):
                data = loaded
        except Exception:
            return False

    profile_sec = data.setdefault("profile", {})
    if isinstance(profile_sec, dict):
        profile_sec["exit_type"] = "Normal"
        profile_sec["exited_cleanly"] = True
        profile_sec["cookie_controls_mode"] = 0
        dcsv = profile_sec.setdefault("default_content_setting_values", {})
        if isinstance(dcsv, dict):
            dcsv["cookies"] = 1

    session_sec = data.setdefault("session", {})
    if isinstance(session_sec, dict):
        session_sec["restore_on_startup"] = 1

    bg_sec = data.setdefault("background_mode", {})
    if isinstance(bg_sec, dict):
        bg_sec["enabled"] = False

    browser_sec = data.setdefault("browser", {})
    if isinstance(browser_sec, dict):
        clear_data = browser_sec.get("clear_data")
        if isinstance(clear_data, dict):
            for k in list(clear_data.keys()):
                if "on_exit" in str(k).lower():
                    clear_data[k] = False

    try:
        tmp_path = f"{prefs_path}.{os.getpid()}.tmp"
        with open(tmp_path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False)
        os.replace(tmp_path, prefs_path)
        return True
    except Exception:
        return False


def auto_start_chrome(port=9222, profile=None, default_profile=None, log=print):
    """Membuka Chrome dengan remote debugging dan profil mandiri agar tidak bentrok dengan Chrome lain."""
    profile_dir = resolve_profile_dir(port, profile, default_profile=default_profile)
    if is_port_listening(port):
        log(f"[OK] Google Chrome aktif dan terdeteksi di port {port}.")
        return True

    log(f"[INFO] Chrome belum aktif di port {port}. Membuka Chrome khusus otomatis (profil: {profile_dir})...")
    chrome_bin = find_chrome_binary()
    if not chrome_bin:
        log("[ERROR] chrome.exe tidak ditemukan di lokasi standar!")
        return False

    os.makedirs(profile_dir, exist_ok=True)
    ensure_persistent_chrome_prefs(profile_dir)
    args_list = [
        "--new-window",
        f"--remote-debugging-port={port}",
        "--remote-allow-origins=*",
        f"--user-data-dir={profile_dir}",
        "--no-first-run",
        "--no-default-browser-check",
        "--disable-session-crashed-bubble",
        "--disable-background-timer-throttling",
        "--disable-backgrounding-occluded-windows",
        "--disable-renderer-backgrounding",
        "--disable-features=CalculateNativeWinOcclusion,IntensiveWakeUpThrottling",
        "https://pr.social/tasks",
    ]
    launched = False
    if os.name == "nt":
        try:
            import ctypes
            arg_str = subprocess.list2cmdline(args_list)
            rc = ctypes.windll.shell32.ShellExecuteW(None, "open", chrome_bin, arg_str, None, 1)
            launched = rc > 32
        except Exception:
            launched = False

    if not launched:
        si = subprocess.STARTUPINFO()
        si.dwFlags |= subprocess.STARTF_USESHOWWINDOW
        si.wShowWindow = 1  # SW_SHOWNORMAL
        flags = getattr(subprocess, "DETACHED_PROCESS", 0) | getattr(subprocess, "CREATE_NEW_PROCESS_GROUP", 0)
        subprocess.Popen([chrome_bin] + args_list, startupinfo=si, creationflags=flags, close_fds=True)

    for _ in range(15):
        time.sleep(1)
        if is_port_listening(port):
            log(f"[OK] Google Chrome berhasil dibuka di port {port}!")
            return True

    log("[WARNING] Chrome sedang dibuka, silakan tunggu...")
    return True


def find_pr_window(driver):
    """Temukan handle tab PR.SOCIAL yang aktif, atau buka jika belum ada."""
    for h in list(driver.window_handles):
        try:
            driver.switch_to.window(h)
            if "pr.social" in (driver.current_url or "") or "PR.SOCIAL" in (driver.title or ""):
                return h
        except Exception:
            continue

    if driver.window_handles:
        driver.switch_to.window(driver.window_handles[0])
    driver.get("https://pr.social/tasks")
    time.sleep(3)
    return driver.current_window_handle


def cleanup_extra_tabs(driver, pr_window):
    """Tutup semua tab selain tab PR.SOCIAL agar tidak menumpuk selama ribuan siklus."""
    try:
        handles = list(driver.window_handles)
        for h in handles:
            if h != pr_window:
                try:
                    driver.switch_to.window(h)
                    driver.close()
                except Exception:
                    pass
        if pr_window in driver.window_handles:
            driver.switch_to.window(pr_window)
        elif driver.window_handles:
            driver.switch_to.window(driver.window_handles[0])
    except Exception:
        pass


def get_connected_browser(
    port=9222,
    profile=None,
    default_profile=DEFAULT_PROFILE,
    chromedriver_path=DEFAULT_CHROMEDRIVER,
    log=print,
):
    """Hubungkan Selenium ke Chrome yang berjalan pada port remote debugging tertentu."""
    auto_start_chrome(port, profile, default_profile=default_profile, log=log)
    time.sleep(1.5)

    options = Options()
    options.add_experimental_option("debuggerAddress", f"127.0.0.1:{port}")

    if chromedriver_path is None:
        chromedriver_path = resolve_chromedriver(log=log)
    service = Service(executable_path=chromedriver_path) if chromedriver_path and os.path.exists(chromedriver_path) else None
    if service is None:
        log("[WARNING] ChromeDriver lokal tidak ditemukan; memakai Selenium Manager (butuh internet dan tidak boleh diblokir Smart App Control).")

    try:
        driver = webdriver.Chrome(service=service, options=options) if service else webdriver.Chrome(options=options)
        log(f"[OK] Berhasil terkoneksi ke browser Chrome desktop! (driver: {chromedriver_path or 'Selenium Manager'})")
    except Exception as e:
        log(f"[ERROR] Tidak dapat terhubung ke Chrome: {e}")
        low = str(e).lower()
        if "unable to obtain driver" in low or "driver location" in low:
            chrome_version = installed_chrome_version() or "(versi tidak terdeteksi)"
            log("[PETUNJUK] Selenium Manager tidak bisa menyediakan ChromeDriver (diblokir Smart App Control / tanpa internet).")
            log(f"          1) Unduh ChromeDriver untuk Chrome {chrome_version}.")
            log(r"          2) Simpan sebagai C:\automation1\chromedriver.exe, atau set env PRSOCIAL_CHROMEDRIVER=C:\path\chromedriver.exe.")
            log("          3) Pastikan chromedriver.exe tidak diblokir Windows (Smart App Control).")
        return None

    try:
        driver.maximize_window()
    except Exception:
        pass

    try:
        driver.execute_cdp_cmd("Emulation.setFocusEmulationEnabled", {"enabled": True})
    except Exception:
        pass

    pr_window = find_pr_window(driver)
    cleanup_extra_tabs(driver, pr_window)
    log(f"[OK] Menggunakan tab PR.SOCIAL: '{driver.title}'")
    return driver


# =========================================================
# UI & TASK SELECTION HELPERS
# =========================================================
def safe_click(driver, element, allow_js_fallback=True):
    """Klik elemen dengan scroll + ActionChains, plus fallback jika terhalang."""
    driver.execute_script("arguments[0].scrollIntoView({block: 'center', inline: 'center'});", element)
    time.sleep(random.uniform(0.2, 0.45))
    try:
        ActionChains(driver).move_to_element(element).click().perform()
        return True
    except (MoveTargetOutOfBoundsException, ElementClickInterceptedException, WebDriverException) as e:
        if not allow_js_fallback:
            raise e
        try:
            element.click()
            return True
        except Exception:
            driver.execute_script("arguments[0].click();", element)
            return True


def cancel_current_task(driver, log):
    """Batalkan tugas yang sedang macet agar siklus berikutnya tidak tersangkut."""
    try:
        yes_btns = driver.find_elements(By.CSS_SELECTOR, 'button[data-go="cancel-yes"]')
        if yes_btns:
            log("      -> Mengonfirmasi pembatalan tugas ('Ya, batalkan')...")
            safe_click(driver, yes_btns[0])
            time.sleep(2)
            return True

        cancel_btns = driver.find_elements(By.CSS_SELECTOR, 'button[data-go="cancel"]')
        if cancel_btns:
            log("      -> Membatalkan tugas yang bermasalah...")
            safe_click(driver, cancel_btns[0])
            time.sleep(1)
            yes_btns = driver.find_elements(By.CSS_SELECTOR, 'button[data-go="cancel-yes"]')
            if yes_btns:
                safe_click(driver, yes_btns[0])
                time.sleep(2)
            return True
    except Exception as e:
        log(f"      -> [WARNING] Gagal membatalkan tugas: {e}")
    return False


def get_panel_text(driver):
    """Ambil teks panel detail tugas di sebelah kanan."""
    panel_els = driver.find_elements(By.CSS_SELECTOR, 'aside.card.s-task, .s-task')
    return (panel_els[0].text or "") if panel_els else ""


def _wait_for_task_list_loaded(driver, timeout=7.0):
    """Tunggu sampai daftar tugas (button.trow) selesai dimuat setelah ganti platform/refresh."""
    deadline = time.time() + timeout
    while time.time() < deadline:
        if driver.find_elements(By.CSS_SELECTOR, 'button.trow'):
            return True
        if detect_rate_limit_announcement(driver):
            return True
        try:
            body_low = (driver.find_element(By.CSS_SELECTOR, '.tlist, .tasks, main').text or "").lower()
            if any(k in body_low for k in ("0 tasks", "0 tugas", "no tasks", "tidak ada tugas")):
                return True
        except Exception:
            pass
        time.sleep(0.4)
    return False


def ensure_platform_selected(driver, net_key, log):
    """Pastikan filter platform (instagram / tiktok / twitter) aktif."""
    btns = driver.find_elements(By.CSS_SELECTOR, f'button.nrow[data-net="{net_key}"]')
    if not btns:
        return False
    cls = btns[0].get_attribute("class") or ""
    if "on" not in cls:
        safe_click(driver, btns[0])
        label = PLATFORM_CONFIG.get(net_key, {}).get("label", net_key.capitalize())
        log(f"      -> Platform {label} diaktifkan.")
        _wait_for_task_list_loaded(driver, timeout=7.0)
    return True


def _build_task_row_xpath(task_titles):
    """Buat XPath baris tugas yang cocok dengan salah satu judul (ID/EN, case-insensitive)."""
    if isinstance(task_titles, str):
        task_titles = (task_titles,)
    norm = "translate(normalize-space(.), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz')"
    conds = " or ".join(f"contains({norm}, '{t.lower()}')" for t in task_titles)
    return f"//button[contains(@class, 'trow') and ({conds})]"


def _find_follow_task_rows(driver, task_titles):
    """Cari semua baris tugas Ikuti/Follow secara lebih peka, tunggu loading jika daftar masih kosong."""
    row_xpath = _build_task_row_xpath(task_titles)
    if not driver.find_elements(By.CSS_SELECTOR, 'button.trow'):
        _wait_for_task_list_loaded(driver, timeout=5.0)
    rows = driver.find_elements(By.XPATH, row_xpath)
    if rows:
        return rows
    # Coba scroll area daftar tugas (tengah) untuk memancing elemen jika di bawah viewport
    try:
        driver.execute_script(
            "document.querySelectorAll('.tlist, .tasks, main').forEach(el => { el.scrollTop = el.scrollHeight; });"
        )
        time.sleep(0.5)
        rows = driver.find_elements(By.XPATH, row_xpath)
        if rows:
            return rows
        driver.execute_script(
            "document.querySelectorAll('.tlist, .tasks, main').forEach(el => { el.scrollTop = 0; });"
        )
    except Exception:
        pass
    return rows


def detect_rate_limit_announcement(driver):
    """
    Deteksi announcement istirahat / batas limit di halaman tugas PR.Social
    (mis. 'A break to keep your accounts safe / Hourly limit reached: 50. 6 min').
    Return (wait_seconds, summary) jika terdeteksi, atau None jika tidak ada.
    """
    markers = (
        "a break to keep your accounts safe",
        "istirahat untuk menjaga keamanan akun",
        "hourly limit reached",
        "batas per jam tercapai",
        "daily limit reached",
        "batas harian tercapai",
        "limit reached",
        "batas tercapai",
    )
    texts = []
    for sel in (".tlist", ".tasks", "main", "body"):
        try:
            for el in driver.find_elements(By.CSS_SELECTOR, sel):
                t = (el.text or "").strip()
                if t:
                    texts.append(t)
        except Exception:
            pass
    if not texts:
        return None

    full_text = "\n".join(texts)
    lower_text = full_text.lower()
    if not any(m in lower_text for m in markers):
        return None

    lines = [ln.strip() for ln in full_text.splitlines() if ln.strip()]
    snippet_lines = []
    for idx, ln in enumerate(lines):
        if any(m in ln.lower() for m in markers):
            start = max(0, idx - 1)
            end = min(len(lines), idx + 4)
            snippet_lines = lines[start:end]
            break

    snippet = " | ".join(snippet_lines) if snippet_lines else "Rate limit / break announcement"
    sn_low = snippet.lower()

    total_sec = 0
    for m in re.finditer(r"(\d+)\s*(?:h|hr|hrs|hour|hours|jam)\b", sn_low):
        total_sec += int(m.group(1)) * 3600
    for m in re.finditer(r"(\d+)\s*(?:m|min|mins|minute|minutes|menit|mnt)\b", sn_low):
        total_sec += int(m.group(1)) * 60
    for m in re.finditer(r"(\d+)\s*(?:s|sec|secs|second|seconds|detik|dtk)\b", sn_low):
        total_sec += int(m.group(1))

    if total_sec <= 0:
        total_sec = 180  # fallback aman 3 menit
    return total_sec + 5, snippet


def _is_prsocial_restricted(driver):
    """Deteksi apakah akun PR.Social sendiri terkena restrict / ban / verifikasi bot."""
    cur_url = (driver.current_url or "").lower()
    if any(k in cur_url for k in ("/banned", "/restricted", "/suspended", "/captcha")):
        return f"URL: {driver.current_url}"
    try:
        body_text = (driver.find_element(By.TAG_NAME, "body").text or "").lower()
    except Exception:
        body_text = ""
    if not body_text:
        return None
    markers = (
        "account has been restricted",
        "your account is restricted",
        "akun anda dibatasi",
        "akun anda ditangguhkan",
        "account suspended",
        "account banned",
        "suspicious activity detected",
        "aktivitas mencurigakan",
        "automated behavior",
        "perilaku otomatis",
    )
    for m in markers:
        if m in body_text:
            return m
    return None


def find_resume_button(driver, task_titles=None):
    """
    Cari tombol 'Buka tugas tersebut' / 'Open that task' (data-go="resume")
    saat masih ada tugas lain yang sedang dikerjakan.
    """
    selectors = [
        'aside.card.s-task button[data-go="resume"]',
        '.s-task button[data-go="resume"]',
    ]
    for css in selectors:
        els = [el for el in driver.find_elements(By.CSS_SELECTOR, css) if el.is_displayed()]
        if els:
            return els[0]

    xpath = (
        "//aside[contains(@class,'s-task')]//*[self::button or self::a]"
        "[contains(normalize-space(.), 'Buka tugas tersebut') or contains(normalize-space(.), 'Open that task')]"
    )
    els = [el for el in driver.find_elements(By.XPATH, xpath) if el.is_displayed()]
    if els:
        return els[0]

    top_acts = [el for el in driver.find_elements(By.CSS_SELECTOR, 'button.act[data-go="resume"]') if el.is_displayed()]
    if top_acts:
        if not task_titles:
            return top_acts[0]
        if isinstance(task_titles, str):
            task_titles = (task_titles,)
        act_lower = (top_acts[0].text or "").lower()
        if any(t.lower() in act_lower for t in task_titles):
            return top_acts[0]

    return None


def find_another_task_button(driver):
    """
    Cari tombol 'Tugas berikutnya' / 'Cari tugas lain' / 'Tampilkan tugas lain'
    di panel tugas saat kuota tugas sudah terisi semua atau habis.
    """
    selectors = [
        'aside.card.s-task button[data-go="next"]',
        '.s-task button[data-go="next"]',
        'aside.card.s-task button[data-go="feed"]',
        '.s-task button[data-go="feed"]',
        'button[data-go="next"]',
    ]
    for css in selectors:
        els = [
            el for el in driver.find_elements(By.CSS_SELECTOR, css)
            if el.is_displayed() and el.is_enabled()
        ]
        if els:
            return els[0]

    xpath = (
        "//aside[contains(@class,'s-task')]//*[self::button or self::a]"
        "[contains(normalize-space(.), 'Cari tugas lain') "
        "or contains(normalize-space(.), 'Find another task') "
        "or contains(normalize-space(.), 'Tugas berikutnya') "
        "or contains(normalize-space(.), 'Next task') "
        "or contains(normalize-space(.), 'Tampilkan tugas lain') "
        "or contains(normalize-space(.), 'Show other tasks')]"
    )
    els = [
        el for el in driver.find_elements(By.XPATH, xpath)
        if el.is_displayed() and el.is_enabled()
    ]
    if els:
        return els[0]

    return None


def is_quota_full_notice(panel_text):
    """Deteksi apakah teks panel menunjukkan kuota tugas sudah penuh/habis/ditutup."""
    lower = (panel_text or "").lower()
    keywords = (
        "semua slot",
        "slot terakhir",
        "diambil orang lain",
        "kuota",
        "terisi",
        "habis",
        "sudah diambil",
        "all places are taken",
        "someone took the last place",
        "fully claimed",
        "cari tugas lain",
        "find another task",
        "tugas berikutnya",
        "next task",
        "tugas ini ditutup",
        "this task is closed",
    )
    return any(k in lower for k in keywords)


def resume_active_task(driver, resume_btn, expected_platform, log, allow_any_platform=False):
    """
    Klik 'Buka tugas tersebut' untuk menyelesaikan tugas aktif yang tertunda terlebih dahulu,
    lalu lanjutkan alur pengerjaan seperti biasa.
    """
    btn_label = (resume_btn.text or "").strip() or "Buka tugas tersebut"
    log(f"      -> [INFO] Ada tugas lain yang sedang dikerjakan! Menekan '{btn_label}'...")
    safe_click(driver, resume_btn)

    deadline = time.time() + 10
    while time.time() < deadline:
        if driver.find_elements(By.CSS_SELECTOR, 'button[data-go="file"]') and not driver.find_elements(By.CSS_SELECTOR, 'button[data-go="apicheck"]'):
            log("      -> [WARNING] Tugas aktif yang terbuka meminta unggah tangkapan layar (bukan follow otomatis).")
            return "FAIL"

        do_open = driver.find_elements(By.CSS_SELECTOR, 'a[data-go="do-open"]')
        if do_open:
            href = (do_open[0].get_attribute("href") or "").lower()
            detected = detect_platform_from_url(href, default=expected_platform)
            if not allow_any_platform and detected and detected != expected_platform:
                log(f"      -> [WARNING] Tugas aktif yang terbuka milik platform lain ({href}). Tidak dibatalkan.")
                return "FAIL"
            log(f"      -> [OK] Tugas yang tertunda berhasil dibuka ({href}). Lanjut ke flow pengerjaan...")
            return "STARTED"

        if driver.find_elements(By.CSS_SELECTOR, 'button[data-go="start"]'):
            return "RETRY"

        time.sleep(0.3)

    log("      -> [WARNING] Panel tugas aktif belum muncul setelah menekan 'Buka tugas tersebut'.")
    return "FAIL"


def select_and_start_or_resume_task(
    driver,
    net_key,
    task_title,
    expected_domain=None,
    log=print,
    max_attempts=500,
    allow_any_platform=False,
):
    """
    Pilih baris tugas sesuai platform, tekan 'Mulai', serta tangani otomatis:
    1. Tugas aktif belum selesai ('Anda masih memiliki tugas lain...' -> tekan 'Buka tugas tersebut')
    2. Kuota/slot tugas habis ('Semua slot sudah terisi' -> tekan 'Tugas berikutnya' / 'Cari tugas lain' terus sampai habis)
    3. Announcement istirahat / limit ('A break to keep your accounts safe' -> tunggu sesuai waktu announcement)

    Return:
      "STARTED"  -> Link do-open siap dieksekusi di langkah berikutnya
      "NO_TASKS" -> Benar-benar tidak ada tugas tersedia
      "RATE_LIMIT:<sec>:<reason>" -> Ada announcement tunggu
      "FAIL"     -> Gagal/terkendala
    """
    cfg = PLATFORM_CONFIG.get(net_key, {})
    task_titles = cfg.get("alt_titles") or (task_title,)
    expected_platform = net_key if net_key in PLATFORM_CONFIG else detect_platform_from_url(expected_domain, default=net_key)
    row_xpath = _build_task_row_xpath(task_titles)
    tried_targets = set()

    for _attempt in range(max_attempts):
        panel_text = get_panel_text(driver)
        is_target_panel = any(t.lower() in panel_text.lower() for t in task_titles)

        if is_target_panel and driver.find_elements(By.CSS_SELECTOR, 'a[data-go="do-open"]'):
            log(f"      -> Tugas ({task_title}) sudah dalam status dikerjakan.")
            return "STARTED"

        resume_btn = find_resume_button(driver, task_titles=None if allow_any_platform else task_titles)
        if resume_btn:
            res = resume_active_task(
                driver,
                resume_btn,
                expected_platform,
                log,
                allow_any_platform=allow_any_platform,
            )
            if res == "RETRY":
                continue
            return res

        start_btns = driver.find_elements(By.CSS_SELECTOR, 'button[data-go="start"]') if is_target_panel else []
        another_btn = find_another_task_button(driver)
        if another_btn and not start_btns:
            label = (another_btn.text or "").strip() or "Tugas berikutnya"
            log(f"      -> [INFO] Kuota/slot tugas habis. Menekan '{label}' (lanjut cari tugas berikutnya)...")
            sel_rows = driver.find_elements(By.CSS_SELECTOR, 'button.trow.sel')
            if sel_rows:
                tried_targets.add((sel_rows[0].text or "").strip())
            safe_click(driver, another_btn)
            time.sleep(0.8)
            ensure_platform_selected(driver, net_key, log)
            continue

        if not start_btns:
            rows = _find_follow_task_rows(driver, task_titles)
            if not rows:
                ann = detect_rate_limit_announcement(driver)
                if ann:
                    wait_sec, reason = ann
                    return f"RATE_LIMIT:{wait_sec}:{reason}"
                log(f"      -> [INFO] Tidak ada tugas '{task_title}' tersedia saat ini.")
                return "NO_TASKS"

            chosen_idx = None
            for idx, r in enumerate(rows):
                r_key = (r.text or "").strip()
                if r_key not in tried_targets:
                    chosen_idx = idx
                    break

            if chosen_idx is None:
                ann = detect_rate_limit_announcement(driver)
                if ann:
                    wait_sec, reason = ann
                    return f"RATE_LIMIT:{wait_sec}:{reason}"
                log(f"      -> [INFO] Semua tugas '{task_title}' ({len(rows)} baris) yang tampil sudah penuh/habis.")
                return "NO_TASKS"

            for retry in range(2):
                try:
                    rows = driver.find_elements(By.XPATH, row_xpath)
                    if not rows or chosen_idx >= len(rows):
                        return "NO_TASKS"
                    target_row = rows[chosen_idx]
                    row_label = (target_row.text or "").replace("\n", " ").strip()
                    tried_targets.add((target_row.text or "").strip())
                    log(f"      -> Memilih tugas: '{row_label}'")
                    safe_click(driver, target_row)
                    # Tunggu cepat hingga tombol Start/Next/do-open muncul (responsif untuk war tugas)
                    for _ in range(16):
                        if (
                            driver.find_elements(By.CSS_SELECTOR, 'button[data-go="start"]')
                            or driver.find_elements(By.CSS_SELECTOR, 'a[data-go="do-open"]')
                            or find_another_task_button(driver)
                            or find_resume_button(driver, task_titles=None if allow_any_platform else task_titles)
                        ):
                            break
                        time.sleep(0.15)
                    break
                except StaleElementReferenceException:
                    if retry == 1:
                        raise
                    time.sleep(0.5)

            if driver.find_elements(By.CSS_SELECTOR, 'a[data-go="do-open"]'):
                return "STARTED"

            resume_btn = find_resume_button(driver, task_titles=None if allow_any_platform else task_titles)
            if resume_btn:
                res = resume_active_task(
                    driver,
                    resume_btn,
                    expected_platform,
                    log,
                    allow_any_platform=allow_any_platform,
                )
                if res == "RETRY":
                    continue
                return res

            start_btns = driver.find_elements(By.CSS_SELECTOR, 'button[data-go="start"]')
            another_btn = find_another_task_button(driver)
            if another_btn and not start_btns:
                label = (another_btn.text or "").strip() or "Tugas berikutnya"
                log(f"      -> [INFO] Semua slot sudah terisi/ditutup. Menekan '{label}'...")
                safe_click(driver, another_btn)
                time.sleep(random.uniform(0.8, 1.4))
                ensure_platform_selected(driver, net_key, log)
                continue

        if not start_btns:
            disabled_btns = driver.find_elements(By.CSS_SELECTOR, '.s-task .tk-f button.btn-p[disabled]')
            if disabled_btns:
                log(f"      -> [INFO] Jeda cooldown ({disabled_btns[0].text.strip()}), menunggu...")
                time.sleep(3)
                continue
            log("      -> [WARNING] Tombol Mulai tidak ditemukan.")
            return "FAIL"

        sel_rows = driver.find_elements(By.CSS_SELECTOR, 'button.trow.sel')
        if sel_rows:
            tried_targets.add((sel_rows[0].text or "").strip())

        log(f"      -> Menekan: '{start_btns[0].text.strip()}'")
        safe_click(driver, start_btns[0])

        outcome = None
        deadline = time.time() + 10
        while time.time() < deadline:
            if driver.find_elements(By.CSS_SELECTOR, 'a[data-go="do-open"]'):
                return "STARTED"

            resume_btn = find_resume_button(driver, task_titles=None if allow_any_platform else task_titles)
            if resume_btn:
                res = resume_active_task(
                    driver,
                    resume_btn,
                    expected_platform,
                    log,
                    allow_any_platform=allow_any_platform,
                )
                if res == "RETRY":
                    outcome = "RETRY"
                    break
                return res

            another_btn = find_another_task_button(driver)
            if another_btn:
                label = (another_btn.text or "").strip() or "Tugas berikutnya"
                log(f"      -> [INFO] Semua slot sudah terisi / kuota habis! Menekan '{label}'...")
                safe_click(driver, another_btn)
                time.sleep(random.uniform(0.8, 1.4))
                ensure_platform_selected(driver, net_key, log)
                outcome = "RETRY"
                break

            disabled_btns = driver.find_elements(By.CSS_SELECTOR, '.s-task .tk-f button.btn-p[disabled]')
            if disabled_btns and ("mulai dalam" in (disabled_btns[0].text or "").lower() or "start in" in (disabled_btns[0].text or "").lower()):
                log(f"      -> [INFO] Cooldown aktif ({disabled_btns[0].text.strip()}), menunggu...")
                time.sleep(2.0)
                outcome = "RETRY"
                break

            time.sleep(0.15)

        if outcome == "RETRY":
            continue

        log("      -> [WARNING] Link profil belum muncul setelah klik Mulai.")
        return "FAIL"

    log("      -> [INFO] Batas percobaan cari tugas lain tercapai untuk siklus ini.")
    return "NO_TASKS"


# =========================================================
# EKSEKUSI FOLLOW DI TAB PLATFORM (INSTAGRAM & TIKTOK)
# =========================================================
def _is_instagram_suspended(driver):
    """Deteksi apakah halaman Instagram menampilkan alert suspend / verifikasi manusia."""
    cur_url = (driver.current_url or "").lower()
    if "accounts/suspended" in cur_url or "__coig_ufac" in cur_url or "/challenge/" in cur_url:
        return True
    try:
        page_text = (driver.find_element(By.TAG_NAME, "body").text or "").lower()
    except Exception:
        page_text = ""
    suspend_phrases = (
        "konfirmasikan bahwa anda adalah manusia",
        "confirm you're human",
        "confirm that you are human",
        "confirm it's you",
        "bantu kami mengonfirmasi",
        "your account has been suspended",
        "akun anda ditangguhkan",
        "we suspended your account",
        "kami menangguhkan akun anda",
        "account has been disabled",
        "akun anda dinonaktifkan",
    )
    return any(p in page_text for p in suspend_phrases)


def _is_instagram_soft_blocked(driver):
    """Deteksi pembatasan sementara / action block Instagram sebelum memicu suspend."""
    try:
        page_text = (driver.find_element(By.TAG_NAME, "body").text or "").lower()
    except Exception:
        page_text = ""
    soft_phrases = (
        "try again later",
        "coba lagi nanti",
        "try again in a few",
        "coba lagi dalam beberapa",
        "we restrict certain activity",
        "we've restricted",
        "kami membatasi aktivitas tertentu",
        "action blocked",
        "tindakan diblokir",
        "temporarily blocked",
        "dibatasi sementara",
        "please wait a few minutes",
        "wait a few moments",
        "harap tunggu beberapa menit",
        "tunggu beberapa saat",
        "limit how often you can do certain things",
        "membatasi seberapa sering",
        "too many requests",
    )
    return any(p in page_text for p in soft_phrases)


def _follow_instagram_in_tab(driver, log):
    """Klik tombol Follow di tab Instagram yang sedang aktif. Return: 'OK', 'BROKEN', 'SUSPENDED', 'SOFT_BLOCKED', atau 'FAIL'."""
    if _is_instagram_suspended(driver):
        suspend_url = driver.current_url or "https://www.instagram.com/accounts/suspended/"
        log(f"[SUSPEND] Akun Instagram terkena suspend/verifikasi manusia! URL: {suspend_url}")
        return "SUSPENDED"

    if _is_instagram_soft_blocked(driver):
        log("[IG_COOLDOWN] Terdeteksi batasan sementara Instagram (Try Again Later / Action Blocked).")
        return "SOFT_BLOCKED"

    if "accounts/login" in (driver.current_url or ""):
        log("[PERINGATAN] Instagram meminta login! Silakan login di Chrome, bot menunggu...")
        while "accounts/login" in (driver.current_url or ""):
            if _is_instagram_suspended(driver):
                suspend_url = driver.current_url or "https://www.instagram.com/accounts/suspended/"
                log(f"[SUSPEND] Akun Instagram terkena suspend/verifikasi manusia! URL: {suspend_url}")
                return "SUSPENDED"
            time.sleep(3)
        time.sleep(3)

    if _is_instagram_suspended(driver):
        suspend_url = driver.current_url or "https://www.instagram.com/accounts/suspended/"
        log(f"[SUSPEND] Akun Instagram terkena suspend/verifikasi manusia! URL: {suspend_url}")
        return "SUSPENDED"

    page_text = (driver.find_element(By.TAG_NAME, "body").text or "").lower()
    if "sorry, this page isn't available" in page_text or "maaf, halaman ini tidak tersedia" in page_text:
        log("      -> [SKIP] Halaman profil Instagram tidak tersedia / akun dihapus.")
        return "BROKEN"

    following = driver.find_elements(
        By.XPATH,
        "//button[contains(., 'Following') or contains(., 'Mengikuti') or contains(., 'Requested') or contains(., 'Diminta')]",
    )
    if following:
        log("      -> Akun ini sudah di-follow / diminta sebelumnya.")
        return "OK"

    follow_btn = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((
            By.XPATH,
            "//button[.//div[text()='Follow' or text()='Ikuti' or text()='Follow Back' or text()='Ikuti Balik'] "
            "or normalize-space(text())='Follow' or normalize-space(text())='Ikuti']",
        ))
    )
    # Anti-suspend: jeda natural + scroll ringan sebelum klik Follow agar perilaku terlihat manusiawi
    try:
        driver.execute_script("window.scrollBy({top: arguments[0], behavior: 'smooth'});", random.randint(45, 165))
        if random.random() < 0.35:
            time.sleep(random.uniform(0.7, 1.4))
            driver.execute_script("window.scrollBy({top: arguments[0], behavior: 'smooth'});", random.randint(-60, 80))
    except Exception:
        pass
    time.sleep(random.uniform(1.8, 3.6))

    safe_click(driver, follow_btn)
    log("      -> [SUKSES] Tombol 'Follow' di Instagram berhasil diklik!")

    try:
        WebDriverWait(driver, 5).until(
            EC.presence_of_element_located((
                By.XPATH,
                "//button[contains(., 'Following') or contains(., 'Mengikuti') or contains(., 'Requested') or contains(., 'Diminta')]",
            ))
        )
    except TimeoutException:
        time.sleep(1.2)

    if _is_instagram_suspended(driver):
        suspend_url = driver.current_url or "https://www.instagram.com/accounts/suspended/"
        log(f"[SUSPEND] Akun Instagram terkena suspend/verifikasi manusia! URL: {suspend_url}")
        return "SUSPENDED"
    if _is_instagram_soft_blocked(driver):
        log("[IG_COOLDOWN] Instagram menampilkan batasan sementara setelah klik Follow.")
        return "SOFT_BLOCKED"

    time.sleep(random.uniform(0.4, 0.8))
    return "OK"


def _follow_tiktok_in_tab(driver, tiktok_url, log):
    """Klik tombol Follow di tab TikTok yang sedang aktif. Return: 'OK', 'BROKEN', atau 'FAIL'."""
    if "/login" in (driver.current_url or "").lower():
        log("[PERINGATAN] TikTok meminta login! Silakan login di Chrome, bot menunggu...")
        while "/login" in (driver.current_url or "").lower():
            time.sleep(3)
        time.sleep(3)

    page_text = (driver.find_element(By.TAG_NAME, "body").text or "").lower()
    if (
        "couldn't find this account" in page_text
        or "couldn't find this page" in page_text
        or "tidak dapat menemukan akun ini" in page_text
        or "akun tidak ditemukan" in page_text
    ):
        log("      -> [SKIP] Halaman profil TikTok tidak tersedia / akun dihapus.")
        return "BROKEN"

    already_following = driver.find_elements(
        By.XPATH,
        "//button[@data-e2e='follow-button' and ("
        ".//span[contains(text(),'Following')] or .//span[contains(text(),'Mengikuti')] "
        "or .//span[contains(text(),'Friends')] or .//span[contains(text(),'Teman')])]",
    )
    if already_following:
        log("      -> Akun ini sudah di-follow sebelumnya. Lanjut ke verifikasi...")
        return "OK"

    follow_btns = WebDriverWait(driver, 10).until(
        EC.presence_of_all_elements_located((By.CSS_SELECTOR, 'button[data-e2e="follow-button"]'))
    )

    target_username = ""
    if tiktok_url and "/@" in tiktok_url:
        target_username = tiktok_url.rstrip("/").split("/@")[-1].split("?")[0].lower()

    follow_btn = None
    for btn in follow_btns:
        aria = (btn.get_attribute("aria-label") or "").lower()
        if target_username and target_username in aria:
            follow_btn = btn
            log(f"      -> Tombol Follow target ditemukan: '{btn.get_attribute('aria-label')}'")
            break

    if not follow_btn and follow_btns:
        follow_btn = follow_btns[0]
        log(f"      -> Menggunakan tombol Follow pertama: '{follow_btn.get_attribute('aria-label')}'")

    if not follow_btn:
        log("      -> [WARNING] Tombol Follow TikTok tidak ditemukan!")
        return "FAIL"

    safe_click(driver, follow_btn)
    log("      -> [SUKSES] Tombol 'Follow' di TikTok berhasil diklik!")

    try:
        WebDriverWait(driver, 5).until(
            EC.presence_of_element_located((
                By.XPATH,
                "//button[@data-e2e='follow-button' and ("
                ".//span[contains(text(),'Following')] or .//span[contains(text(),'Mengikuti')] "
                "or .//span[contains(text(),'Friends')] or .//span[contains(text(),'Teman')])]",
            ))
        )
    except TimeoutException:
        time.sleep(random.uniform(2.0, 3.5))
    return "OK"


def _is_x_following_btn(btn, target_username=""):
    """Cek apakah elemen tombol X menyatakan sudah Following / Unfollow / Pending."""
    aria = (btn.get_attribute("aria-label") or "").lower()
    testid = (btn.get_attribute("data-testid") or "").lower()
    text = (btn.text or "").lower()

    if target_username and "@" in aria and target_username not in aria:
        return False

    if testid.endswith("-unfollow"):
        return True
    if any(k in aria for k in ("unfollow @", "berhenti mengikuti @", "following @", "mengikuti @", "pending @", "tertunda @")):
        return True
    if any(k in text for k in ("following", "mengikuti", "pending", "tertunda")):
        return True
    return False


def _is_x_follow_btn(btn):
    """Cek apakah elemen tombol X adalah tombol untuk Follow (belum followed)."""
    if _is_x_following_btn(btn):
        return False
    aria = (btn.get_attribute("aria-label") or "").lower()
    testid = (btn.get_attribute("data-testid") or "").lower()
    if testid.endswith("-follow"):
        return True
    if aria.startswith("follow @") or aria.startswith("ikuti @"):
        return True
    return False


def _follow_x_in_tab(driver, x_url, log):
    """
    Klik tombol Follow di tab X (x.com / twitter.com) sesuai DOM live (xds-button & fallback legacy).
    Return: 'OK', 'BROKEN', atau 'FAIL'
    """
    cur_url = (driver.current_url or "").lower()
    if "/i/flow/login" in cur_url or cur_url.rstrip("/").endswith("/login") or "/login?" in cur_url:
        log("[PERINGATAN] X meminta login! Silakan login di Chrome, bot menunggu...")
        while "/login" in (driver.current_url or "").lower():
            time.sleep(3)
        time.sleep(3)

    # Tunggu tombol profil X (data-slot="xds-button" atau legacy data-testid) termuat
    try:
        WebDriverWait(driver, 15).until(
            lambda d: d.find_elements(
                By.CSS_SELECTOR,
                'button[data-slot="xds-button"][aria-label*="@"], '
                '[data-testid$="-follow"], [data-testid$="-unfollow"]',
            )
        )
    except Exception:
        pass

    page_text = (driver.find_element(By.TAG_NAME, "body").text or "").lower()
    broken_phrases = (
        "this account doesn’t exist",
        "this account doesn't exist",
        "akun ini tidak ada",
        "account suspended",
        "akun ditangguhkan",
        "hmm...this page doesn’t exist",
        "hmm...this page doesn't exist",
        "halaman ini tidak ada",
    )
    if any(p in page_text for p in broken_phrases):
        log("      -> [SKIP] Halaman profil X tidak tersedia / ditangguhkan.")
        return "BROKEN"

    target_username = ""
    if x_url:
        target_username = x_url.split("?")[0].rstrip("/").split("/")[-1].lstrip("@").lower()

    candidate_css = (
        'button[data-slot="xds-button"][aria-label*="@"], '
        'button[aria-label*="@"], '
        '[data-testid$="-unfollow"], '
        '[data-testid$="-follow"]'
    )
    all_btns = driver.find_elements(By.CSS_SELECTOR, candidate_css)

    # 1. Cek apakah akun target sudah di-follow (aria-label: "Unfollow @username" / "Following @username")
    for btn in all_btns:
        if not btn.is_displayed():
            continue
        if _is_x_following_btn(btn, target_username=target_username):
            log(f"      -> Akun X ini sudah di-follow sebelumnya ('{btn.get_attribute('aria-label')}').")
            return "OK"

    # 2. Cari tombol Follow milik username target (hindari tombol Follow di sidebar 'Who to follow')
    follow_btn = None
    for btn in all_btns:
        if not btn.is_displayed():
            continue
        aria = (btn.get_attribute("aria-label") or "").lower()
        if _is_x_follow_btn(btn) and target_username and target_username in aria:
            follow_btn = btn
            log(f"      -> Tombol Follow X target ditemukan: '{btn.get_attribute('aria-label')}'")
            break

    # Fallback jika username redirect / berbeda huruf: ambil tombol Follow pertama yang bukan di sidebar kanan
    if not follow_btn:
        for btn in all_btns:
            if btn.is_displayed() and _is_x_follow_btn(btn):
                follow_btn = btn
                log(f"      -> Menggunakan tombol Follow X utama: '{btn.get_attribute('aria-label') or btn.text.strip()}'")
                break

    if not follow_btn:
        log("      -> [WARNING] Tombol Follow X tidak ditemukan!")
        return "FAIL"

    safe_click(driver, follow_btn)
    log("      -> [SUKSES] Tombol 'Follow' di X berhasil diklik!")

    try:
        WebDriverWait(driver, 6).until(
            lambda d: any(
                _is_x_following_btn(b, target_username=target_username)
                for b in d.find_elements(By.CSS_SELECTOR, candidate_css)
            )
        )
    except TimeoutException:
        time.sleep(random.uniform(2.0, 3.0))
    return "OK"


# =========================================================
# SIKLUS TUGAS TERPADU (INSTAGRAM, TIKTOK, & X)
# =========================================================
def execute_platform_task_cycle(
    driver,
    platform="instagram",
    log=print,
    allow_any_platform=True,
    tunggu_tiktok=5.0,
):
    """
    Menjalankan 1 siklus tugas untuk platform 'instagram', 'tiktok', atau 'twitter' (X) dengan logika seragam.
    Return:
      "OK"       -> Berhasil selesai
      "NO_TASKS" -> Tugas untuk platform tersebut sedang habis / belum tertaut
      "FAIL"     -> Terkendala pada siklus ini
    """
    cfg = PLATFORM_CONFIG[platform]
    label = cfg["label"]
    task_title = cfg["task_title"]
    expected_domain = cfg["domain"]

    wait = WebDriverWait(driver, 12)
    try:
        driver.execute_cdp_cmd("Emulation.setFocusEmulationEnabled", {"enabled": True})
    except Exception:
        pass

    pr_window = find_pr_window(driver)
    cleanup_extra_tabs(driver, pr_window)

    log("\n" + "=" * 55)
    log(f">>> MEMULAI TUGAS {label.upper()}")
    log("=" * 55)

    if "login" in (driver.current_url or ""):
        log("[PERINGATAN] Anda belum login ke akun PR.SOCIAL di jendela Chrome ini!")
        log("Silakan login terlebih dahulu di browser Chrome tersebut, bot akan otomatis mendeteksi.")
        while "login" in (driver.current_url or ""):
            time.sleep(3)
        log("[OK] Login terdeteksi, melanjutkan proses...")
        driver.get("https://pr.social/tasks")
        time.sleep(3)

    # 1. Pastikan di /tasks
    current_url = driver.current_url or ""
    if "/tasks" not in current_url or "my-tasks" in current_url:
        log("[1/6] Menavigasi ke https://pr.social/tasks...")
        driver.get("https://pr.social/tasks")
        time.sleep(3)
    else:
        log("[1/6] Sudah di halaman tugas.")

    pr_restrict = _is_prsocial_restricted(driver)
    if pr_restrict:
        log(f"[STOP_SUSPEND] Akun PR.Social terdeteksi terkena restrict/verifikasi ({pr_restrict}). Menghentikan bot agar akun aman!")
        return "SUSPENDED"

    # Jika ada tombol 'Tugas berikutnya' sisa siklus sebelumnya, klik dulu
    leftover_next = driver.find_elements(By.CSS_SELECTOR, 'button[data-go="next"]')
    if leftover_next:
        try:
            safe_click(driver, leftover_next[0])
            time.sleep(1.5)
        except Exception:
            pass

    # 2. Box Platform: Pilih Instagram / TikTok / X
    log(f"[2/6] Memilih platform '{label}'...")
    try:
        net_btn = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, f'button.nrow[data-net="{platform}"]')))
        if net_btn.find_elements(By.CSS_SELECTOR, 'i.lk'):
            log(f"      -> [INFO] Akun {label} belum tertaut di PR.Social (terkunci). Melewati {label}...")
            return "NO_TASKS"
        if "on" not in (net_btn.get_attribute("class") or ""):
            safe_click(driver, net_btn)
            log(f"      -> Platform {label} aktif.")
            _wait_for_task_list_loaded(driver, timeout=7.0)
        else:
            log(f"      -> Platform {label} sudah aktif.")
    except Exception as e:
        log(f"[INFO] Platform {label} tidak tersedia / gagal dipilih: {e}")
        return "NO_TASKS"

    # 3. Pilih tugas, tangani 'Buka tugas tersebut' / 'Semua slot sudah terisi', & klik Mulai
    log("[3/6] Memilih tugas & menekan tombol 'Mulai'...")
    try:
        start_status = select_and_start_or_resume_task(
            driver,
            net_key=platform,
            task_title=task_title,
            expected_domain=expected_domain,
            log=log,
            allow_any_platform=allow_any_platform,
        )
        if start_status != "STARTED":
            return start_status
    except Exception as e:
        log(f"[ERROR] Gagal memilih/memulai tugas {label}: {e}")
        return "FAIL"

    # 4. Klik kotak kecil (a[data-go="do-open"])
    log(f"[4/6] Mengklik kotak kecil di sebelah link {label}...")
    initial_handles = set(driver.window_handles)
    target_url = None
    qb_clicked = False
    try:
        qb_btn = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'a.qb[data-go="do-open"], a[data-go="do-open"]')))
        target_url = qb_btn.get_attribute("href")
        log(f"      -> Kotak kecil ditemukan! Link profil: {target_url}")
        try:
            qb_btn.click()
        except Exception:
            safe_click(driver, qb_btn, allow_js_fallback=True)
        qb_clicked = True
    except Exception as e:
        log(f"[WARNING] Klik kotak kecil gagal: {e}")
        if not target_url:
            return "FAIL"

    # Deteksi platform aktual dari URL target (penting jika baru saja resume tugas platform lain)
    actual_platform = detect_platform_from_url(target_url, default=platform)
    actual_label = PLATFORM_CONFIG[actual_platform]["label"]

    # 5. Pindah ke tab target & klik Follow (selalu bersihkan tab di finally)
    log(f"[5/6] Buka tab profil {actual_label} & Follow...")
    broken_link = False
    suspended_ig = False
    soft_blocked_ig = False
    try:
        target_window = None
        if qb_clicked:
            for _ in range(14):
                new_handles = [h for h in driver.window_handles if h not in initial_handles]
                if new_handles:
                    target_window = new_handles[-1]
                    break
                time.sleep(0.15)

        if target_window:
            driver.switch_to.window(target_window)
        elif target_url:
            log(f"      -> Membuka tab baru ke link {actual_label}...")
            driver.switch_to.new_window("tab")
            driver.get(target_url)
        else:
            log(f"[ERROR] Tidak ada tab atau URL {actual_label}.")
            return "FAIL"

        try:
            driver.execute_cdp_cmd("Emulation.setFocusEmulationEnabled", {"enabled": True})
        except Exception:
            pass

        try:
            WebDriverWait(driver, 10).until(
                lambda d: d.execute_script("return document.readyState") == "complete"
            )
        except Exception:
            pass

        if actual_platform == "tiktok":
            time.sleep(max(float(tunggu_tiktok), random.uniform(3.0, 4.5)))
        else:
            time.sleep(random.uniform(2.5, 4.0))

        log(f"      -> Di tab {actual_label}: {driver.current_url}")

        if actual_platform == "tiktok":
            follow_res = _follow_tiktok_in_tab(driver, target_url, log)
        elif actual_platform == "twitter":
            follow_res = _follow_x_in_tab(driver, target_url, log)
        else:
            follow_res = _follow_instagram_in_tab(driver, log)

        if follow_res == "BROKEN":
            broken_link = True
        elif follow_res == "SUSPENDED":
            suspended_ig = True
        elif follow_res == "SOFT_BLOCKED":
            soft_blocked_ig = True

    except Exception as e:
        log(f"[WARNING] Tab {actual_label}: {e}")
    finally:
        cleanup_extra_tabs(driver, pr_window)
        log(f"      -> Tab {actual_label} ditutup. Kembali ke PR.Social.")
        time.sleep(0.3)

    if suspended_ig:
        log("[STOP_SUSPEND] Bot dihentikan otomatis karena akun Instagram terkena suspend!")
        return "SUSPENDED"

    if soft_blocked_ig:
        cancel_current_task(driver, log)
        return "SOFT_BLOCKED"

    if broken_link:
        cancel_current_task(driver, log)
        return "FAIL"

    # 6. Tekan tombol 'Periksa follow saya' & 'Tugas berikutnya'
    log("[6/6] Menekan tombol 'Periksa follow saya'...")
    try:
        if driver.find_elements(By.CSS_SELECTOR, 'button[data-go="file"]') and not driver.find_elements(By.CSS_SELECTOR, 'button[data-go="apicheck"]'):
            log(f"      -> [WARNING] Tugas {actual_label} meminta unggah tangkapan layar (tidak memakai Periksa follow saya otomatis).")
            return "FAIL"
        periksa_btn = wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, 'button.btn-p[data-go="apicheck"], button[data-go="apicheck"]'))
        )
        safe_click(driver, periksa_btn)
        log("      -> Tombol 'Periksa follow saya' berhasil ditekan!")

        try:
            WebDriverWait(driver, 12).until(
                lambda d: len(d.find_elements(By.CSS_SELECTOR, 'button[data-go="next"]')) > 0
                or len(d.find_elements(By.CSS_SELECTOR, 'button[data-go="apicheck"]')) == 0
            )
        except TimeoutException:
            retry_apicheck = driver.find_elements(By.CSS_SELECTOR, 'button[data-go="apicheck"]')
            if retry_apicheck:
                log("      -> Mencoba klik ulang 'Periksa follow saya'...")
                safe_click(driver, retry_apicheck[0])
                time.sleep(5)
                if driver.find_elements(By.CSS_SELECTOR, 'button[data-go="apicheck"]'):
                    log("      -> [WARNING] Verifikasi belum lolos. Membatalkan tugas agar tidak macet.")
                    cancel_current_task(driver, log)
                    return "FAIL"
    except Exception as e:
        log(f"[ERROR] Gagal menekan 'Periksa follow saya': {e}")
        cancel_current_task(driver, log)
        return "FAIL"

    try:
        next_btn = WebDriverWait(driver, 8).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, 'button[data-go="next"]'))
        )
        safe_click(driver, next_btn)
        log("      -> Tombol 'Tugas berikutnya' ditekan. Siap siklus selanjutnya!")
        time.sleep(0.5)
        return "OK"
    except Exception:
        log("      -> Siap untuk siklus berikutnya.")
        return "OK"


def run_bot_loop(
    start_platform,
    fallback_platform=None,
    platform_sequence=None,
    total_tugas=10000,
    jeda_min=4.0,
    jeda_max=7.5,
    port=9222,
    profile=DEFAULT_PROFILE,
    chromedriver_path=DEFAULT_CHROMEDRIVER,
    auto_switch=True,
    tunggu_tiktok=5.0,
    log=print,
    cycle_fn=None,
):
    """
    Loop utama bot dengan auto-switch antar platform (IG <-> TikTok <-> X):
    - Jika tugas di platform aktif habis ('NO_TASKS') dan auto_switch=True,
      langsung alihkan ke platform berikutnya dalam urutan tanpa jeda 10 detik.
    - Jeda 10 detik + refresh hanya dilakukan jika semua platform sama-sama habis (atau auto_switch=False).
    """
    if platform_sequence:
        sequence = list(platform_sequence)
    elif fallback_platform:
        sequence = [start_platform, fallback_platform]
        for p in DEFAULT_SEQUENCE:
            if p not in sequence:
                sequence.append(p)
    else:
        sequence = [start_platform] + [p for p in DEFAULT_SEQUENCE if p != start_platform]

    start_label = PLATFORM_CONFIG[sequence[0]]["label"]
    seq_labels = " -> ".join(PLATFORM_CONFIG[p]["label"] for p in sequence)
    mode_desc = f"Auto-Switch ({seq_labels})" if auto_switch else f"Khusus {start_label}"

    log("\n=======================================================")
    log(f"   BOT OTOMASI PR.SOCIAL {start_label.upper()} TASK (PYTHON)")
    log(f"   Target: {total_tugas} Tugas | Port: {port} | Profil: {profile}")
    log(f"   Mode  : {mode_desc} | Auto-Recover Aktif")
    log("=======================================================")

    driver = get_connected_browser(
        port=port,
        profile=profile,
        chromedriver_path=chromedriver_path,
        log=log,
    )
    if not driver:
        log("[STOP] Gagal menghubungkan ke browser Chrome.")
        return

    selesai = 0
    gagal = 0
    consecutive_errors = 0
    no_task_streak = 0
    ig_follow_streak = 0
    ig_soft_block_streak = 0
    current_idx = 0
    empty_platforms = set()
    run_cycle = cycle_fn or (
        lambda drv, plat: execute_platform_task_cycle(
            drv,
            platform=plat,
            log=log,
            allow_any_platform=auto_switch,
            tunggu_tiktok=tunggu_tiktok,
        )
    )

    try:
        for i in range(1, total_tugas + 1):
            current_platform = sequence[current_idx]
            cur_label = PLATFORM_CONFIG[current_platform]["label"]
            log(f"\n>>> SIKLUS #{i} [{cur_label}] DARI TOTAL {total_tugas} (Sukses: {selesai} | Gagal: {gagal}) <<<")
            try:
                status = run_cycle(driver, current_platform)

                if status == "OK":
                    selesai += 1
                    consecutive_errors = 0
                    no_task_streak = 0
                    empty_platforms.clear()
                    log(f"[STATUS] Siklus #{i} [{cur_label}] SELESAI SUKSES! (Total Sukses: {selesai})")
                    if current_platform == "instagram":
                        ig_soft_block_streak = 0
                        ig_follow_streak += 1
                        if ig_follow_streak % 45 == 0:
                            long_break = random.uniform(180.0, 300.0)
                            log(f"[ANTI_SUSPEND] Istirahat panjang {long_break / 60:.1f} menit setelah {ig_follow_streak} follow IG agar rate tetap aman...")
                            time.sleep(long_break)
                        elif ig_follow_streak % 15 == 0:
                            break_sec = random.uniform(30.0, 55.0)
                            log(f"[ANTI_SUSPEND] Istirahat singkat {break_sec:.0f} detik setelah {ig_follow_streak} follow IG agar akun tetap aman...")
                            time.sleep(break_sec)
                elif status == "SUSPENDED":
                    log("[STOP_SUSPEND] Menghentikan bot port ini karena Instagram terkena suspend. Selesaikan verifikasi di Instagram lalu jalankan ulang.")
                    break
                elif status == "SOFT_BLOCKED":
                    consecutive_errors = 0
                    no_task_streak = 0
                    ig_soft_block_streak += 1
                    if ig_soft_block_streak >= 3:
                        log("[STOP_SUSPEND] Instagram membatasi aksi follow 3x berturut-turut. Bot dihentikan otomatis demi keamanan akun (istirahatkan akun beberapa jam).")
                        break
                    wait_sec = 900 if ig_soft_block_streak == 1 else 1800
                    log(f"[IG_COOLDOWN] Instagram membatasi sementara aksi follow (#{ig_soft_block_streak}). Istirahat aman {wait_sec // 60} menit agar tidak kena restrict/suspend...")
                    remaining = wait_sec
                    while remaining > 0:
                        time.sleep(min(15, remaining))
                        remaining -= 15
                    driver.get("https://pr.social/tasks")
                    time.sleep(2)
                    empty_platforms.clear()
                    continue
                elif isinstance(status, str) and status.startswith("RATE_LIMIT:"):
                    parts = status.split(":", 2)
                    wait_sec = int(parts[1]) if len(parts) > 1 and parts[1].isdigit() else 180
                    reason = parts[2] if len(parts) > 2 else "Announcement istirahat"
                    consecutive_errors = 0
                    no_task_streak = 0
                    log(f"[WAIT] Announcement terdeteksi di {cur_label}: {reason}")
                    log(f"[WAIT] Menunggu {wait_sec} detik (~{wait_sec / 60:.1f} menit) sesuai announcement tanpa refresh...")
                    remaining = wait_sec
                    while remaining > 0:
                        step = min(15, remaining)
                        time.sleep(step)
                        remaining -= step
                    driver.get("https://pr.social/tasks")
                    time.sleep(2)
                    empty_platforms.clear()
                    continue
                elif status == "NO_TASKS":
                    consecutive_errors = 0
                    empty_platforms.add(current_platform)

                    next_idx = None
                    if auto_switch:
                        for offset in range(1, len(sequence)):
                            cand_idx = (current_idx + offset) % len(sequence)
                            if sequence[cand_idx] not in empty_platforms:
                                next_idx = cand_idx
                                break

                    if next_idx is not None:
                        next_label = PLATFORM_CONFIG[sequence[next_idx]]["label"]
                        log(f"[SWITCH] Tugas {cur_label} habis! Langsung mengalihkan ke tugas {next_label}...")
                        current_idx = next_idx
                        continue

                    no_task_streak += 1
                    # Polling aman agar PR.Social tidak mendeteksi spam request/klik
                    if no_task_streak <= 3:
                        poll_wait = random.uniform(4.0, 6.5)
                    elif no_task_streak <= 10:
                        poll_wait = random.uniform(7.0, 11.0)
                    else:
                        poll_wait = random.uniform(12.0, 18.0)

                    if auto_switch:
                        all_labels = ", ".join(PLATFORM_CONFIG[p]["label"] for p in sequence)
                        log(f"[WAR_POLL] Tugas {all_labels} kosong (#{no_task_streak}). Cek ulang aman dalam {poll_wait:.1f} detik...")
                    else:
                        log(f"[WAR_POLL] Tugas {cur_label} kosong (#{no_task_streak}). Cek ulang aman dalam {poll_wait:.1f} detik...")
                    time.sleep(poll_wait)

                    if no_task_streak % 20 == 0:
                        driver.get("https://pr.social/tasks")
                        time.sleep(2.5)
                    else:
                        # Refresh ringan daftar tugas via klik tab platform tanpa reload penuh
                        ensure_platform_selected(driver, sequence[0], log)
                    empty_platforms.clear()
                    current_idx = 0
                    continue
                else:
                    gagal += 1
                    consecutive_errors += 1
                    no_task_streak = 0
                    log(f"[STATUS] Siklus #{i} [{cur_label}] terkendala. Lanjut cepat cek tugas berikutnya...")
                    if consecutive_errors >= 2:
                        driver.get("https://pr.social/tasks")
                        time.sleep(2)
                    else:
                        ensure_platform_selected(driver, current_platform, log)

            except WebDriverException as we:
                gagal += 1
                consecutive_errors += 1
                log(f"[RECOVER] Koneksi browser terputus ({type(we).__name__}). Menghubungkan ulang...")
                time.sleep(3)
                new_driver = get_connected_browser(
                    port=port,
                    profile=profile,
                    chromedriver_path=chromedriver_path,
                    log=log,
                )
                if new_driver:
                    driver = new_driver
                else:
                    log("[ERROR] Gagal reconnect Chrome. Menunggu 15 detik...")
                    time.sleep(15)
                    continue

            if consecutive_errors >= 5:
                log("[RECOVER] Terjadi 5 kendala berturut-turut. Jeda pendinginan 20 detik & refresh...")
                consecutive_errors = 0
                time.sleep(20)
                try:
                    driver.get("https://pr.social/tasks")
                    time.sleep(3)
                except Exception:
                    pass

            if i < total_tugas:
                if status == "OK":
                    if current_platform == "instagram":
                        jeda = random.uniform(3.0, 5.5)
                    else:
                        jeda = random.uniform(jeda_min, jeda_max)
                    log(f"[JEDA] Menunggu {jeda:.1f} detik sebelum tugas berikutnya...")
                    time.sleep(jeda)
                else:
                    if current_platform == "instagram":
                        jeda = random.uniform(1.5, 3.0)
                    else:
                        jeda = random.uniform(0.8, 1.5)
                    log(f"[WAR_RETRY] Lanjut dalam {jeda:.1f} detik...")
                    time.sleep(jeda)

    except KeyboardInterrupt:
        log("\n[STOP] Dihentikan oleh pengguna (Ctrl+C).")
    finally:
        log(f"\n[SELESAI] Total tugas sukses: {selesai} | Total gagal: {gagal}")
