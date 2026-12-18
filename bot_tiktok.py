"""
========================================================
   BOT OTOMASI PR.SOCIAL - TIKTOK & AUTO-SWITCH IG / X
   Versi : 2.1  |  Platform : TikTok <-> Instagram <-> X
   Deskripsi:
       Bot ini otomatis mengerjakan tugas 'Ikuti di TikTok'
       di PR.Social menggunakan Chrome desktop lokal (CDP).
       Jika tugas TikTok habis, otomatis beralih ke
       Instagram dan X, atau sebaliknya.
========================================================

CARA MENJALANKAN:
  - Port 9222: python -u bot_tiktok.py --port 9222
  - Port 9223: python -u bot_tiktok.py --port 9223
  - Atau double-click run_bot_tiktok.bat
"""

from prsocial_common import (
    is_port_listening,
    resolve_profile_dir as _resolve_profile_dir,
    parse_bot_args,
    auto_start_chrome as _auto_start_chrome,
    find_pr_window,
    cleanup_extra_tabs,
    get_connected_browser as _get_connected_browser,
    execute_platform_task_cycle,
    run_bot_loop,
)

# =========================================================
# KONFIGURASI BOT TIKTOK (AUTO-SWITCH KE INSTAGRAM & X)
# =========================================================
TOTAL_TUGAS = 10000
JEDA_MIN = 4.5
JEDA_MAX = 8.0
TUNGGU_TIKTOK = 5.0
CHROME_PORT = 9222
CHROME_PROFILE = r"C:\ChromeProfile"
CHROMEDRIVER_PATH = None  # otomatis: env PRSOCIAL_CHROMEDRIVER -> chromedriver.exe di folder project -> cache Selenium


def log(msg):
    """Print dengan flush agar langsung muncul di terminal Windows."""
    print(msg, flush=True)


def resolve_profile_dir(port, profile=None):
    return _resolve_profile_dir(port, profile, default_profile=CHROME_PROFILE)


def parse_args():
    return parse_bot_args(
        description="Bot Otomasi PR.Social TikTok (auto-switch ke Instagram & X jika tugas habis)",
        default_port=CHROME_PORT,
        default_profile=CHROME_PROFILE,
        default_total=TOTAL_TUGAS,
    )


def auto_start_chrome(port=9222, profile=None):
    return _auto_start_chrome(port=port, profile=profile, default_profile=CHROME_PROFILE, log=log)


def get_connected_browser(port=9222, profile=None):
    return _get_connected_browser(
        port=port,
        profile=profile,
        default_profile=CHROME_PROFILE,
        chromedriver_path=CHROMEDRIVER_PATH,
        log=log,
    )


def execute_task_cycle(driver, platform="tiktok", allow_any_platform=True):
    """Menjalankan 1 siklus tugas (default TikTok, atau platform hasil switch)."""
    return execute_platform_task_cycle(
        driver,
        platform=platform,
        log=log,
        allow_any_platform=allow_any_platform,
        tunggu_tiktok=TUNGGU_TIKTOK,
    )


def main():
    args = parse_args()
    run_bot_loop(
        start_platform="tiktok",
        platform_sequence=("tiktok", "instagram", "twitter"),
        total_tugas=args.total,
        jeda_min=JEDA_MIN,
        jeda_max=JEDA_MAX,
        port=args.port,
        profile=args.profile,
        chromedriver_path=CHROMEDRIVER_PATH,
        auto_switch=not args.no_switch,
        tunggu_tiktok=TUNGGU_TIKTOK,
        log=log,
    )


if __name__ == "__main__":
    main()
