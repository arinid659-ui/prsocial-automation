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
# KONFIGURASI BOT INSTAGRAM (AUTO-SWITCH KE TIKTOK & X)
# =========================================================
TOTAL_TUGAS = 10000
JEDA_MIN = 4.0
JEDA_MAX = 7.5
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
        description="Bot Otomasi PR.Social Instagram (auto-switch ke TikTok & X jika tugas habis)",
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


def execute_task_cycle(driver, platform="instagram", allow_any_platform=True):
    """Menjalankan 1 siklus tugas (default Instagram, atau platform hasil switch)."""
    return execute_platform_task_cycle(
        driver,
        platform=platform,
        log=log,
        allow_any_platform=allow_any_platform,
    )


def main():
    args = parse_args()
    run_bot_loop(
        start_platform="instagram",
        platform_sequence=("instagram", "tiktok", "twitter"),
        total_tugas=args.total,
        jeda_min=JEDA_MIN,
        jeda_max=JEDA_MAX,
        port=args.port,
        profile=args.profile,
        chromedriver_path=CHROMEDRIVER_PATH,
        auto_switch=not args.no_switch,
        log=log,
    )


if __name__ == "__main__":
    main()
