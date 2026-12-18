"""Setup isolasi otomatis ketika folder project di-copy-paste ke folder baru."""

import os
import json
import glob
import socket
import argparse

from prsocial_common import get_base_dir, is_legacy_automation1


def _is_port_free(port):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(0.25)
        return s.connect_ex(("127.0.0.1", port)) != 0


def _collect_sibling_used_ports(base_dir):
    """Scan folder sebelah (parent dir) yang punya instance_config.json agar port tidak bentrok walau sedang mati."""
    used = set()
    parent = os.path.dirname(os.path.abspath(base_dir))
    norm_self = os.path.normcase(os.path.abspath(base_dir))
    try:
        for entry in os.scandir(parent):
            if not entry.is_dir():
                continue
            if os.path.normcase(os.path.abspath(entry.path)) == norm_self:
                continue
            cfg_file = os.path.join(entry.path, "instance_config.json")
            if not os.path.isfile(cfg_file):
                continue
            try:
                with open(cfg_file, "r", encoding="utf-8") as f:
                    data = json.load(f)
                wp = data.get("web_port")
                if isinstance(wp, int):
                    used.add(wp)
                for p in data.get("ports") or []:
                    if isinstance(p, int):
                        used.add(p)
            except Exception:
                pass
    except Exception:
        pass
    return used


def pick_free_ports(base_dir, count=8):
    used = _collect_sibling_used_ports(base_dir)
    # Cari web_port mulai 8775, kelipatan +10
    web_port = 8775
    while web_port in used or not _is_port_free(web_port):
        web_port += 10

    # Cari blok `count` port Chrome mulai 9322, kelipatan +100 (9322-9328, 9422-9428, ...)
    base_chrome = 9322
    while True:
        block = [base_chrome + i for i in range(count)]
        if all((p not in used and p != web_port and _is_port_free(p)) for p in block):
            return web_port, block
        base_chrome += 100


def setup_new_folder(base_dir=None, force=False, reset_state=True):
    root = os.path.abspath(base_dir or get_base_dir())
    if is_legacy_automation1(root) and not force:
        return {
            "status": "skipped_legacy",
            "message": f"Folder asli {root} dipertahankan (web_port=8765, ports=9222-9229, profil C:\\ChromeProfile*).",
        }

    web_port, chrome_ports = pick_free_ports(root, count=8)
    folder_name = os.path.basename(root) or "PRSocial"
    cfg = {
        "instance_name": folder_name,
        "profile_mode": "portable",
        "web_port": web_port,
        "ports": chrome_ports,
    }
    cfg_path = os.path.join(root, "instance_config.json")
    with open(cfg_path, "w", encoding="utf-8") as f:
        json.dump(cfg, f, indent=2, ensure_ascii=False)
        f.write("\n")

    os.makedirs(os.path.join(root, "profiles"), exist_ok=True)
    os.makedirs(os.path.join(root, "logs"), exist_ok=True)

    removed = []
    if reset_state:
        for pattern in ("dashboard_state.json", "dashboard_state.json.*.tmp"):
            for path in glob.glob(os.path.join(root, pattern)):
                try:
                    os.remove(path)
                    removed.append(os.path.basename(path))
                except OSError:
                    pass
        for path in glob.glob(os.path.join(root, "logs", "*.log")):
            try:
                os.remove(path)
                removed.append(os.path.join("logs", os.path.basename(path)))
            except OSError:
                pass

    return {
        "status": "configured",
        "base_dir": root,
        "instance_name": folder_name,
        "web_port": web_port,
        "ports": chrome_ports,
        "profiles_dir": os.path.join(root, "profiles"),
        "removed": removed,
    }


def main():
    parser = argparse.ArgumentParser(description="Setup folder PR.Social baru agar terisolasi penuh.")
    parser.add_argument("--dir", default=None, help="Target folder (default: folder script)")
    parser.add_argument("--force", action="store_true", help="Paksa setup ulang")
    parser.add_argument("--keep-state", action="store_true", help="Jangan hapus dashboard_state.json dan logs")
    args = parser.parse_args()

    res = setup_new_folder(base_dir=args.dir, force=args.force, reset_state=not args.keep_state)
    if res["status"] == "skipped_legacy":
        print(f"[INFO] {res['message']}")
        return
    print("=====================================================")
    print(f"  SETUP FOLDER BARU SELESAI: {res['instance_name']}")
    print("=====================================================")
    print(f"Folder       : {res['base_dir']}")
    print(f"Web UI Port  : {res['web_port']} (http://127.0.0.1:{res['web_port']})")
    print(f"Chrome Ports : {res['ports'][0]} - {res['ports'][-1]}")
    print(f"Profil Chrome: {res['profiles_dir']}")
    if res["removed"]:
        print(f"State lama dibersihkan: {len(res['removed'])} file")
    print("\nLangkah berikutnya:")
    print("1. Klik 2x launch_desktop_app.vbs (atau jalankan Install_PRSocial_App.bat).")
    print("2. Klik 'Buka Semua Chrome' lalu login PR.Social, IG, TikTok, dan X di folder ini.")


if __name__ == "__main__":
    main()
