"""
====================================================================
   PR.SOCIAL MULTI-PORT DASHBOARD & NONSTOP SUPERVISOR
   Mengelola Port 9222 - 9230 (Chrome + Bot IG/TikTok/X),
   Realtime Wallet Balance Poller, Log Terminal Per Port,
   dan Watchdog Auto-Reconnect Nonstop di Latar Belakang.
====================================================================
"""

import argparse
import collections
from concurrent.futures import ThreadPoolExecutor
import datetime
import faulthandler
import json
import os
import re
import socket
import subprocess
import sys
import threading
import time
import traceback
import urllib.request
import webbrowser
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

try:
    import websocket
except ImportError:
    websocket = None

from prsocial_common import (
    auto_start_chrome,
    get_app_profile_dir,
    get_instance_id,
    get_instance_name,
    get_instance_ports,
    get_web_port,
    is_legacy_automation1,
    is_port_listening,
    resolve_profile_dir,
)

IS_FROZEN = getattr(sys, "frozen", False)
BASE_DIR = os.path.dirname(sys.executable) if IS_FROZEN else os.path.dirname(os.path.abspath(__file__))
RESOURCE_DIR = getattr(sys, "_MEIPASS", BASE_DIR)
LOGS_DIR = os.path.join(BASE_DIR, "logs")
STATE_FILE = os.path.join(BASE_DIR, "dashboard_state.json")
ANALYTICS_FILE = os.path.join(BASE_DIR, "daily_analytics.json")
UI_FILE = os.path.join(RESOURCE_DIR, "dashboard_ui.html")

PORTS = get_instance_ports(BASE_DIR)
DEFAULT_WEB_PORT = get_web_port(BASE_DIR)
CURRENT_WEB_PORT = DEFAULT_WEB_PORT
INSTANCE_NAME = get_instance_name(BASE_DIR)
INSTANCE_ID = get_instance_id(BASE_DIR)
BOT_SCRIPTS = {
    "bot_prsocial.py": "Instagram -> TikTok -> X",
    "bot_tiktok.py": "TikTok -> Instagram -> X",
    "bot_x.py": "X -> Instagram -> TikTok",
}

CREATE_NO_WINDOW = getattr(subprocess, "CREATE_NO_WINDOW", 0)
STARTUP_VBS_NAME = (
    "PRSocial_Dashboard_Autostart.vbs"
    if is_legacy_automation1(BASE_DIR)
    else f"PRSocial_Dashboard_{INSTANCE_ID}.vbs"
)

# Auto-restart watchdog: jeda bertambah (6s -> 12s -> 24s -> ...) sampai maksimum 300s,
# lalu tetap mencoba lagi (tidak berhenti permanen) supaya bot selalu hidup kembali otomatis.
BASE_RETRY_DELAY = 6.0
MAX_RETRY_DELAY = 300.0
MAX_CRASH_STREAK = 6
STABLE_RUN_SECONDS = 60.0


def now_str():
    return time.strftime("%H:%M:%S")


def check_internet_online(timeout=3.0):
    """Cek apakah koneksi internet ke PR.Social / DNS publik tersedia."""
    for host, port in (("pr.social", 443), ("1.1.1.1", 443), ("8.8.8.8", 53)):
        try:
            with socket.create_connection((host, port), timeout=timeout):
                return True
        except OSError:
            continue
    return False


def get_startup_vbs_path():
    appdata = os.environ.get("APPDATA", "")
    if not appdata:
        return None
    startup_dir = os.path.join(
        appdata, "Microsoft", "Windows", "Start Menu", "Programs", "Startup"
    )
    return os.path.join(startup_dir, STARTUP_VBS_NAME)


def is_autostart_installed():
    path = get_startup_vbs_path()
    return bool(path and os.path.exists(path))


def install_autostart():
    path = get_startup_vbs_path()
    if not path:
        return False, "Folder Startup Windows tidak ditemukan."
    os.makedirs(os.path.dirname(path), exist_ok=True)
    if IS_FROZEN:
        run_cmd = f'"""{sys.executable}"" --no-browser"'
    else:
        pythonw = os.path.join(os.path.dirname(sys.executable), "pythonw.exe")
        if not os.path.exists(pythonw):
            pythonw = sys.executable
        dash_path = os.path.join(BASE_DIR, "dashboard.py")
        run_cmd = f'"""{pythonw}"" ""{dash_path}"" --no-browser"'
    base_raw = BASE_DIR.replace('"', '""')
    health_url = f"http://127.0.0.1:{get_web_port(BASE_DIR)}/"
    # VBS di folder Startup ini berjalan terus di background: kalau dashboard
    # mati/crash (port web tidak menjawab), dashboard otomatis dijalankan lagi.
    # Bot yang sebelumnya berjalan akan dilanjutkan oleh dashboard (lihat _load_state).
    vbs_content = (
        'Set WshShell = CreateObject("WScript.Shell")\n'
        '\n'
        'Function DashboardRunning()\n'
        '    DashboardRunning = False\n'
        '    On Error Resume Next\n'
        '    Set http = CreateObject("MSXML2.ServerXMLHTTP.6.0")\n'
        '    http.setTimeouts 1000, 1000, 1000, 2000\n'
        f'    http.Open "GET", "{health_url}", False\n'
        '    http.Send\n'
        '    If Err.Number = 0 Then\n'
        '        If http.Status >= 200 And http.Status < 500 Then DashboardRunning = True\n'
        '    End If\n'
        '    Err.Clear\n'
        'End Function\n'
        '\n'
        'Do\n'
        '    On Error Resume Next\n'
        '    If Not DashboardRunning() Then\n'
        f'        WshShell.CurrentDirectory = "{base_raw}"\n'
        f'        WshShell.Run {run_cmd}, 0, False\n'
        '        WScript.Sleep 20000\n'
        '    End If\n'
        '    On Error GoTo 0\n'
        '    WScript.Sleep 10000\n'
        'Loop\n'
    )
    with open(path, "w", encoding="utf-8") as f:
        f.write(vbs_content)
    return True, path


def remove_autostart():
    path = get_startup_vbs_path()
    if path and os.path.exists(path):
        os.remove(path)
        return True, "Auto-start dihapus."
    return True, "Auto-start belum terpasang."


def _disable_windows_quick_edit():
    """Matikan QuickEdit Mode di Windows CMD agar klik di terminal tidak membekukan dashboard & semua bot."""
    if os.name != "nt":
        return
    try:
        import ctypes
        kernel32 = ctypes.windll.kernel32
        STD_INPUT_HANDLE = -10
        ENABLE_QUICK_EDIT_MODE = 0x0040
        ENABLE_EXTENDED_FLAGS = 0x0080
        h_stdin = kernel32.GetStdHandle(STD_INPUT_HANDLE)
        if h_stdin and h_stdin != -1:
            mode = ctypes.c_uint32()
            if kernel32.GetConsoleMode(h_stdin, ctypes.byref(mode)):
                new_mode = (mode.value & ~ENABLE_QUICK_EDIT_MODE) | ENABLE_EXTENDED_FLAGS
                kernel32.SetConsoleMode(h_stdin, new_mode)
    except Exception:
        pass


class PortSupervisor:
    """Mengelola lifecycle proses bot, log buffer, watchdog reconnect, dan saldo realtime."""

    def __init__(self):
        os.makedirs(LOGS_DIR, exist_ok=True)
        self.lock = threading.RLock()
        self._save_lock = threading.Lock()
        self.procs = {}  # port -> subprocess.Popen
        self.os_pids = {p: [] for p in PORTS}  # port -> list of OS PIDs
        self.logs = {p: collections.deque(maxlen=600) for p in PORTS}
        self.system_logs = collections.deque(maxlen=400)
        self.network_online = True
        self.last_network_check = 0.0
        self.stop_event = threading.Event()

        self.port_data = {}
        for idx, p in enumerate(PORTS, start=1):
            self.port_data[p] = {
                "port": p,
                "label": f"Akun {idx}",
                "profile": resolve_profile_dir(p),
                "desired_running": False,
                "bot_script": "bot_prsocial.py",
                "auto_switch": False,
                "running": False,
                "pid": None,
                "chrome_open": False,
                "username": None,
                "balance": None,
                "today_sum": None,
                "today_tasks": None,
                "linked_accounts": [],
                "pr_url": "https://pr.social/tasks",
                "wallet_url": "https://pr.social/wallet",
                "current_platform": None,
                "sukses": 0,
                "gagal": 0,
                "last_message": "Siap dijalankan",
                "last_balance_sync": None,
                "restart_count": 0,
                "last_start_ts": 0.0,
                "crash_streak": 0,
                "next_retry_ts": 0.0,
                "ig_suspended": False,
                "suspend_url": None,
            }

        self.daily_analytics = {"days": {}}
        self._analytics_dirty = False
        self._balance_pool = ThreadPoolExecutor(max_workers=max(1, len(PORTS)))
        self._last_frame_fetch_ts = {}
        self._load_state()
        self._load_analytics()
        self._load_recent_file_logs()

    def sys_log(self, msg):
        line = f"[{now_str()}] {msg}"
        with self.lock:
            self.system_logs.append(line)
        log_path = os.path.join(LOGS_DIR, "dashboard_system.log")
        try:
            with open(log_path, "a", encoding="utf-8") as f:
                f.write(line + "\n")
        except Exception:
            pass
        try:
            print(line, flush=True)
        except Exception:
            pass

    def append_port_log(self, port, msg):
        line = msg if msg.startswith("[") else f"[{now_str()}] {msg}"
        with self.lock:
            self.logs[port].append(line)
            st = self.port_data[port]
            st["last_message"] = msg[:180]
            self._parse_log_metrics(st, msg)

        log_path = os.path.join(LOGS_DIR, f"port_{port}.log")
        try:
            with open(log_path, "a", encoding="utf-8") as f:
                f.write(line + "\n")
        except Exception:
            pass

    def _parse_log_metrics(self, st, msg):
        m_plat = re.search(r"SIKLUS #\d+\s+\[([^\]]+)\]", msg)
        if m_plat:
            st["current_platform"] = m_plat.group(1)
        m_ok = re.search(r"Total Sukses:\s*(\d+)", msg)
        if m_ok:
            prev_sukses = int(st.get("sukses") or 0)
            new_sukses = int(m_ok.group(1))
            st["sukses"] = new_sukses
            if new_sukses > prev_sukses:
                self._record_daily_sukses(st["port"], new_sukses - prev_sukses)
        m_fail = re.search(r"Total Gagal:\s*(\d+)", msg)
        if m_fail:
            st["gagal"] = int(m_fail.group(1))
        m_switch = re.search(r"Langsung mengalihkan ke tugas\s+([A-Za-z]+)", msg)
        if m_switch:
            st["current_platform"] = m_switch.group(1)
        if "[SUSPEND]" in msg or "[STOP_SUSPEND]" in msg:
            st["ig_suspended"] = True
            st["desired_running"] = False
            st["running"] = False
            st["last_message"] = "IG Suspend! Klik ikon warning merah untuk buka IG"
            m_url = re.search(r"URL:\s*(\S+)", msg)
            if m_url:
                st["suspend_url"] = m_url.group(1)
            elif not st.get("suspend_url"):
                st["suspend_url"] = "https://www.instagram.com/accounts/suspended/"

    def _load_recent_file_logs(self):
        for p in PORTS:
            log_path = os.path.join(LOGS_DIR, f"port_{p}.log")
            if os.path.exists(log_path):
                try:
                    with open(log_path, "r", encoding="utf-8", errors="replace") as f:
                        lines = f.read().splitlines()[-200:]
                    with self.lock:
                        for ln in lines:
                            self.logs[p].append(ln)
                except Exception:
                    pass

    def _load_state(self):
        if not os.path.exists(STATE_FILE):
            return
        try:
            with open(STATE_FILE, "r", encoding="utf-8") as f:
                saved = json.load(f)
            ports_cfg = saved.get("ports", {})
            resume_idx = 0
            for p_str, cfg in ports_cfg.items():
                p = int(p_str)
                if p not in self.port_data:
                    continue
                st = self.port_data[p]
                for key in (
                    "bot_script",
                    "auto_switch",
                    "username",
                    "balance",
                    "today_sum",
                    "today_tasks",
                    "linked_accounts",
                    "label",
                    "ig_suspended",
                    "suspend_url",
                ):
                    if key in cfg:
                        st[key] = cfg[key]
                # Lanjutkan otomatis port yang sebelumnya sedang berjalan
                # (setelah laptop restart, dashboard crash, atau app dibuka ulang).
                # Port yang sengaja dihentikan / akun suspend tetap berhenti.
                if cfg.get("desired_running") and not st.get("ig_suspended"):
                    st["desired_running"] = True
                    st["last_start_ts"] = 0.0
                    st["next_retry_ts"] = time.time() + 8.0 + resume_idx * 5.0
                    resume_idx += 1
            if resume_idx:
                self.sys_log(f"[AUTO-START] {resume_idx} port akan dilanjutkan otomatis.")
        except Exception as e:
            self.sys_log(f"[WARNING] Gagal membaca state tersimpan: {e}")

    def _save_state(self):
        with self.lock:
            payload = {
                "updated_at": time.time(),
                "ports": {
                    str(p): {
                        "label": st["label"],
                        "desired_running": st["desired_running"],
                        "bot_script": st["bot_script"],
                        "auto_switch": st["auto_switch"],
                        "username": st["username"],
                        "balance": st["balance"],
                        "today_sum": st["today_sum"],
                        "today_tasks": st["today_tasks"],
                        "linked_accounts": st["linked_accounts"],
                    }
                    for p, st in self.port_data.items()
                },
            }
        with self._save_lock:
            try:
                tmp = f"{STATE_FILE}.{os.getpid()}.tmp"
                with open(tmp, "w", encoding="utf-8") as f:
                    json.dump(payload, f, indent=2, ensure_ascii=False)
                os.replace(tmp, STATE_FILE)
            except Exception as e:
                self.sys_log(f"[WARNING] Gagal menyimpan state: {e}")

    def _today_key(self):
        return datetime.datetime.now().strftime("%Y-%m-%d")

    def _load_analytics(self):
        if os.path.exists(ANALYTICS_FILE):
            try:
                with open(ANALYTICS_FILE, "r", encoding="utf-8") as f:
                    loaded = json.load(f)
                if isinstance(loaded, dict) and isinstance(loaded.get("days"), dict):
                    self.daily_analytics = loaded
            except Exception as e:
                self.sys_log(f"[WARNING] Gagal membaca daily_analytics.json: {e}")
        today = self._today_key()
        with self.lock:
            days = self.daily_analytics.setdefault("days", {})
            day_obj = days.setdefault(today, {"date": today, "ports": {}})
            p_map = day_obj.setdefault("ports", {})
            for p, st in self.port_data.items():
                ps = str(p)
                entry = p_map.setdefault(ps, {
                    "username": st.get("username"),
                    "start_balance": st.get("balance"),
                    "last_balance": st.get("balance"),
                    "earned": 0.0,
                    "today_sum": st.get("today_sum"),
                    "today_tasks": st.get("today_tasks"),
                    "bot_sukses": 0,
                })
                if st.get("username"):
                    entry["username"] = st["username"]
                if isinstance(st.get("today_sum"), (int, float)):
                    entry["today_sum"] = float(st["today_sum"])
                    entry["earned"] = max(float(entry.get("earned") or 0.0), float(st["today_sum"]))
                if isinstance(st.get("today_tasks"), (int, float)):
                    entry["today_tasks"] = int(st["today_tasks"])
        self._save_analytics()

    def _save_analytics(self):
        with self.lock:
            payload = json.loads(json.dumps(self.daily_analytics))
        with self._save_lock:
            try:
                tmp = f"{ANALYTICS_FILE}.{os.getpid()}.tmp"
                with open(tmp, "w", encoding="utf-8") as f:
                    json.dump(payload, f, indent=2, ensure_ascii=False)
                os.replace(tmp, ANALYTICS_FILE)
            except Exception as e:
                self.sys_log(f"[WARNING] Gagal menyimpan analytics: {e}")

    def _record_daily_sukses(self, port, delta=1):
        today = self._today_key()
        with self.lock:
            days = self.daily_analytics.setdefault("days", {})
            day_obj = days.setdefault(today, {"date": today, "ports": {}})
            p_map = day_obj.setdefault("ports", {})
            st = self.port_data.get(port, {})
            entry = p_map.setdefault(str(port), {
                "username": st.get("username"),
                "start_balance": st.get("balance"),
                "last_balance": st.get("balance"),
                "earned": 0.0,
                "today_sum": st.get("today_sum"),
                "today_tasks": st.get("today_tasks"),
                "bot_sukses": 0,
            })
            entry["bot_sukses"] = int(entry.get("bot_sukses") or 0) + int(delta)
            self._analytics_dirty = True

    def _record_daily_balance(self, port):
        today = self._today_key()
        with self.lock:
            st = self.port_data.get(port, {})
            days = self.daily_analytics.setdefault("days", {})
            day_obj = days.setdefault(today, {"date": today, "ports": {}})
            p_map = day_obj.setdefault("ports", {})
            entry = p_map.setdefault(str(port), {
                "username": st.get("username"),
                "start_balance": st.get("balance"),
                "last_balance": st.get("balance"),
                "earned": 0.0,
                "today_sum": st.get("today_sum"),
                "today_tasks": st.get("today_tasks"),
                "bot_sukses": 0,
            })
            if st.get("username"):
                entry["username"] = st["username"]
            bal = st.get("balance")
            if isinstance(bal, (int, float)):
                if entry.get("start_balance") is None:
                    entry["start_balance"] = float(bal)
                entry["last_balance"] = float(bal)
                delta_bal = max(0.0, float(bal) - float(entry["start_balance"]))
            else:
                delta_bal = 0.0
            t_sum = st.get("today_sum")
            if isinstance(t_sum, (int, float)):
                entry["today_sum"] = float(t_sum)
                entry["earned"] = round(max(float(t_sum), delta_bal), 6)
            else:
                entry["earned"] = round(max(float(entry.get("earned") or 0.0), delta_bal), 6)
            t_tasks = st.get("today_tasks")
            if isinstance(t_tasks, (int, float)):
                entry["today_tasks"] = int(t_tasks)
        self._save_analytics()

    def get_analytics_payload(self, days_limit=14):
        today = self._today_key()
        with self.lock:
            days_dict = self.daily_analytics.get("days", {})
            sorted_dates = sorted(days_dict.keys())[-days_limit:]
            history = []
            for d in sorted_dates:
                d_obj = days_dict.get(d, {})
                p_map = d_obj.get("ports", {})
                day_earned = 0.0
                day_tasks = 0
                active_acc = 0
                for ps, e in p_map.items():
                    e_val = e.get("today_sum") if isinstance(e.get("today_sum"), (int, float)) else (e.get("earned") or 0.0)
                    t_val = e.get("today_tasks") if isinstance(e.get("today_tasks"), (int, float)) else (e.get("bot_sukses") or 0)
                    day_earned += float(e_val or 0.0)
                    day_tasks += int(t_val or 0)
                    if float(e_val or 0.0) > 0 or int(t_val or 0) > 0:
                        active_acc += 1
                history.append({
                    "date": d,
                    "total_earned": round(day_earned, 6),
                    "total_tasks": day_tasks,
                    "active_accounts": active_acc,
                })

            today_obj = days_dict.get(today, {}).get("ports", {})
            today_by_port = []
            for p in PORTS:
                ps = str(p)
                st = self.port_data.get(p, {})
                e = today_obj.get(ps, {})
                e_val = e.get("today_sum") if isinstance(e.get("today_sum"), (int, float)) else (e.get("earned") or 0.0)
                t_val = e.get("today_tasks") if isinstance(e.get("today_tasks"), (int, float)) else (e.get("bot_sukses") or 0)
                today_by_port.append({
                    "port": p,
                    "label": st.get("label") or f"Akun {p}",
                    "username": st.get("username") or e.get("username") or "-",
                    "balance": st.get("balance"),
                    "earned": round(float(e_val or 0.0), 6),
                    "tasks": int(t_val or 0),
                    "bot_sukses": int(e.get("bot_sukses") or 0),
                })

            today_total = sum(x["earned"] for x in today_by_port)
            today_tasks_total = sum(x["tasks"] for x in today_by_port)
            yesterday_date = (datetime.datetime.now() - datetime.timedelta(days=1)).strftime("%Y-%m-%d")
            y_item = next((h for h in history if h["date"] == yesterday_date), None)
            yesterday_total = y_item["total_earned"] if y_item else 0.0
            avg_7d = 0.0
            if history:
                last7 = history[-7:]
                avg_7d = sum(h["total_earned"] for h in last7) / len(last7)

            return {
                "today_date": today,
                "today_earned": round(today_total, 6),
                "today_tasks": today_tasks_total,
                "yesterday_earned": round(yesterday_total, 6),
                "avg_7d": round(avg_7d, 6),
                "history": history,
                "today_by_port": today_by_port,
            }

    def _stream_output(self, port, proc):
        try:
            for raw in iter(proc.stdout.readline, ""):
                if not raw:
                    break
                self.append_port_log(port, raw.rstrip("\r\n"))
        except Exception as e:
            self.append_port_log(port, f"[SUPERVISOR] Stream log berhenti: {e}")
        finally:
            try:
                rc = proc.wait(timeout=2)
            except Exception:
                rc = proc.poll()
            with self.lock:
                if self.procs.get(port) is proc:
                    self.procs.pop(port, None)
                    self.port_data[port]["running"] = False
                    self.port_data[port]["pid"] = None
            self.append_port_log(port, f"[SUPERVISOR] Proses bot berhenti (exit code: {rc}).")

    def _scan_os_bot_pids(self):
        """Scan semua proses python/exe di Windows yang menjalankan bot PR.Social per port."""
        found = {p: [] for p in PORTS}
        if os.name != "nt":
            return found
        try:
            exe_name = os.path.basename(sys.executable)
            ps_cmd = (
                f"Get-CimInstance Win32_Process -Filter \"Name='python.exe' OR Name='pythonw.exe' OR Name='{exe_name}'\" "
                "| Select-Object ProcessId,CommandLine | ConvertTo-Json -Compress"
            )
            res = subprocess.run(
                ["powershell", "-NoProfile", "-Command", ps_cmd],
                capture_output=True,
                text=True,
                timeout=6,
                creationflags=CREATE_NO_WINDOW,
            )
            raw = (res.stdout or "").strip()
            if not raw:
                return found
            items = json.loads(raw)
            if isinstance(items, dict):
                items = [items]
            base_norm = os.path.normcase(os.path.abspath(BASE_DIR))
            for it in items:
                cmd = (it.get("CommandLine") or "")
                pid = it.get("ProcessId")
                if not pid:
                    continue
                if not any(s in cmd for s in BOT_SCRIPTS):
                    continue
                cmd_lower = cmd.lower()
                # Isolasi per folder: proses milik folder ini mengandung BASE_DIR di command line.
                if base_norm not in cmd_lower:
                    continue
                m = re.search(r"--port\s+(\d+)", cmd)
                p = int(m.group(1)) if m else PORTS[0]
                if p in found:
                    found[p].append(int(pid))
        except Exception:
            pass
        return found

    def _kill_pid_tree(self, pid):
        try:
            subprocess.run(
                ["taskkill", "/F", "/T", "/PID", str(pid)],
                capture_output=True,
                timeout=5,
                creationflags=CREATE_NO_WINDOW,
            )
        except Exception:
            pass

    def _note_restart_attempt(self, port, now=None):
        """
        Catat percobaan restart otomatis.
        Return (boleh_restart, delay_detik_berikutnya).
        Kalau bot terus mati cepat, auto-restart dijeda (desired_running=False) agar tidak restart storm.
        """
        now = time.time() if now is None else now
        with self.lock:
            st = self.port_data[port]
            ran_for = (now - st["last_start_ts"]) if st.get("last_start_ts") else STABLE_RUN_SECONDS + 1
            if ran_for < STABLE_RUN_SECONDS:
                st["crash_streak"] = int(st.get("crash_streak", 0)) + 1
            else:
                st["crash_streak"] = 1
            streak = st["crash_streak"]
            delay = min(BASE_RETRY_DELAY * (2 ** (streak - 1)), MAX_RETRY_DELAY)
            st["next_retry_ts"] = now + delay
            if streak > MAX_CRASH_STREAK:
                # Jangan berhenti permanen: tetap coba lagi dengan jeda maksimum
                # agar bot otomatis hidup kembali begitu penyebabnya hilang.
                delay = MAX_RETRY_DELAY
                st["next_retry_ts"] = now + delay
                st["last_message"] = (
                    f"Bot gagal berulang ({streak}x). Mencoba lagi otomatis dalam {delay:.0f} detik."
                )
            return True, delay

    def start_port(self, port, bot_script=None, auto_switch=None, manual=True):
        if port not in self.port_data:
            return False, f"Port {port} tidak valid."

        os_map = self._scan_os_bot_pids()
        with self.lock:
            self.os_pids.update(os_map)
            st = self.port_data[port]
            if manual:
                st["crash_streak"] = 0
                st["next_retry_ts"] = 0.0
            if bot_script and bot_script in BOT_SCRIPTS:
                st["bot_script"] = bot_script
            if auto_switch is not None:
                st["auto_switch"] = bool(auto_switch)
            st["desired_running"] = True
            st["ig_suspended"] = False
            st["suspend_url"] = None

            existing = self.procs.get(port)
            if existing and existing.poll() is None:
                st["running"] = True
                st["pid"] = existing.pid
                self._save_state()
                return True, f"Port {port} sudah berjalan (PID {existing.pid})."

            orphan_pids = self.os_pids.get(port, [])
            if orphan_pids:
                st["running"] = True
                st["pid"] = orphan_pids[0]
                self._save_state()
                self.append_port_log(port, f"[SUPERVISOR] Bot port {port} sudah berjalan di background (PID {orphan_pids}). Tidak menjalankan ganda.")
                return True, f"Port {port} sudah berjalan di background (PID {orphan_pids[0]})."

            if IS_FROZEN:
                cmd = [
                    sys.executable,
                    "--run-bot",
                    st["bot_script"],
                    "--port",
                    str(port),
                    "--profile",
                    st["profile"],
                ]
            else:
                script_path = os.path.join(BASE_DIR, st["bot_script"])
                if not os.path.exists(script_path):
                    st["desired_running"] = False
                    self._save_state()
                    return False, f"Script {st['bot_script']} tidak ditemukan."

                cmd = [
                    sys.executable,
                    "-u",
                    script_path,
                    "--port",
                    str(port),
                    "--profile",
                    st["profile"],
                ]
            if not st["auto_switch"]:
                cmd.append("--no-switch")

            # Pastikan jendela Chrome untuk port ini terbuka & terlihat terlebih dahulu
            if not is_port_listening(port):
                auto_start_chrome(port=port, profile=st["profile"], log=lambda m: self.append_port_log(port, m))
            else:
                self._bring_chrome_to_front(port)

            env = os.environ.copy()
            env["PYTHONIOENCODING"] = "utf-8"
            proc = subprocess.Popen(
                cmd,
                cwd=BASE_DIR,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True,
                encoding="utf-8",
                errors="replace",
                bufsize=1,
                creationflags=CREATE_NO_WINDOW,
                env=env,
            )
            self.procs[port] = proc
            st["running"] = True
            st["pid"] = proc.pid
            st["last_start_ts"] = time.time()
            self._save_state()

        self.append_port_log(
            port,
            f"[SUPERVISOR] Menjalankan {st['bot_script']} di port {port} (PID {proc.pid})...",
        )
        t = threading.Thread(target=self._stream_output, args=(port, proc), daemon=True)
        t.start()
        return True, f"Port {port} dijalankan (PID {proc.pid})."

    def stop_port(self, port):
        if port not in self.port_data:
            return False, f"Port {port} tidak valid."
        with self.lock:
            st = self.port_data[port]
            st["desired_running"] = False
            proc = self.procs.pop(port, None)
            st["running"] = False
            st["pid"] = None
            st["last_message"] = "Dihentikan oleh pengguna"
            self._save_state()

        killed_any = False
        if proc and proc.poll() is None:
            try:
                proc.terminate()
                proc.wait(timeout=3)
            except Exception:
                try:
                    proc.kill()
                except Exception:
                    pass
            killed_any = True

        # Pastikan semua proses bot orphan untuk port ini juga ikut dihentikan
        os_map = self._scan_os_bot_pids()
        for pid in os_map.get(port, []):
            self._kill_pid_tree(pid)
            killed_any = True

        with self.lock:
            self.os_pids[port] = []

        if killed_any:
            self.append_port_log(port, f"[SUPERVISOR] Bot port {port} dihentikan.")
        return True, f"Port {port} dihentikan."

    def start_ports(self, ports, bot_script=None, auto_switch=None):
        results = {}
        for p in ports:
            ok, msg = self.start_port(p, bot_script=bot_script, auto_switch=auto_switch)
            results[p] = {"ok": ok, "message": msg}
            time.sleep(0.35)
        return results

    def stop_ports(self, ports):
        results = {}
        for p in ports:
            ok, msg = self.stop_port(p)
            results[p] = {"ok": ok, "message": msg}
        return results

    def _bring_chrome_to_front(self, port):
        """Fokuskan jendela Chrome milik port tertentu ke depan layar via CDP."""
        if websocket is None:
            return False
        try:
            with urllib.request.urlopen(
                f"http://127.0.0.1:{port}/json", timeout=2.0
            ) as resp:
                raw_tabs = resp.read().decode("utf-8")
            tabs = json.loads(raw_tabs)
            target_tab = next(
                (t for t in tabs if t.get("type") == "page" and "pr.social" in (t.get("url") or "")),
                None,
            ) or next((t for t in tabs if t.get("type") == "page"), None)
            if not target_tab or not target_tab.get("webSocketDebuggerUrl"):
                return False

            ws = websocket.create_connection(target_tab["webSocketDebuggerUrl"], timeout=2.5)
            try:
                ws.send(json.dumps({"id": 1, "method": "Page.bringToFront"}))
                ws.send(json.dumps({
                    "id": 2,
                    "method": "Browser.getWindowForTarget",
                    "params": {"targetId": target_tab["id"]},
                }))
                win_id = None
                win_state = None
                for _ in range(4):
                    resp = json.loads(ws.recv())
                    if resp.get("id") == 2:
                        if "result" in resp:
                            win_id = resp["result"].get("windowId")
                            win_state = (resp["result"].get("bounds") or {}).get("windowState")
                        break
                if win_id and win_state == "minimized":
                    ws.send(json.dumps({
                        "id": 3,
                        "method": "Browser.setWindowBounds",
                        "params": {"windowId": win_id, "bounds": {"windowState": "normal"}},
                    }))
                    ws.recv()
            finally:
                ws.close()
            return True
        except Exception:
            return False

    def open_chrome_for_port(self, port):
        if port not in self.port_data:
            return False, "Port tidak valid."
        profile = self.port_data[port]["profile"]
        already_open = is_port_listening(port)
        if already_open:
            brought = self._bring_chrome_to_front(port)
            with self.lock:
                self.port_data[port]["chrome_open"] = True
            if brought:
                return True, f"Chrome port {port} ({profile}) sudah aktif dan ditampilkan ke depan."
            return True, f"Chrome port {port} ({profile}) sudah aktif berjalan."

        ok = auto_start_chrome(port=port, profile=profile, log=lambda m: self.append_port_log(port, m))
        if ok:
            self._bring_chrome_to_front(port)
        with self.lock:
            self.port_data[port]["chrome_open"] = is_port_listening(port)
        return ok, f"Chrome port {port} ({profile}) {'berhasil dibuka' if ok else 'gagal dibuka'}."

    def open_url_in_port_chrome(self, port, url):
        """Buka URL tertentu (mis. Instagram suspend) langsung di Chrome milik port tersebut."""
        if port not in self.port_data:
            return False, "Port tidak valid."
        target_url = url or "https://www.instagram.com/"
        if not is_port_listening(port):
            ok = auto_start_chrome(port=port, profile=self.port_data[port]["profile"], log=lambda m: self.append_port_log(port, m))
            if not ok:
                return False, f"Gagal membuka Chrome port {port}."
            time.sleep(1.5)

        try:
            raw_tabs = urllib.request.urlopen(f"http://127.0.0.1:{port}/json", timeout=2.0).read().decode("utf-8")
            tabs = json.loads(raw_tabs)
            existing = next(
                (t for t in tabs if t.get("type") == "page" and "instagram.com" in (t.get("url") or "").lower()),
                None,
            )
            if existing and existing.get("webSocketDebuggerUrl"):
                ws = websocket.create_connection(existing["webSocketDebuggerUrl"], timeout=2.5)
                try:
                    ws.send(json.dumps({"id": 1, "method": "Page.bringToFront"}))
                    ws.recv()
                finally:
                    ws.close()
                self._bring_chrome_to_front(port)
                return True, f"Tab Instagram di Chrome port {port} ditampilkan ke depan."

            req = urllib.request.Request(f"http://127.0.0.1:{port}/json/new?{target_url}", method="PUT")
            try:
                new_tab = json.loads(urllib.request.urlopen(req, timeout=3.0).read().decode("utf-8"))
            except Exception:
                new_tab = json.loads(urllib.request.urlopen(f"http://127.0.0.1:{port}/json/new?{target_url}", timeout=3.0).read().decode("utf-8"))
            if new_tab.get("webSocketDebuggerUrl") and websocket is not None:
                ws = websocket.create_connection(new_tab["webSocketDebuggerUrl"], timeout=2.5)
                try:
                    ws.send(json.dumps({"id": 1, "method": "Page.bringToFront"}))
                    ws.recv()
                finally:
                    ws.close()
            self._bring_chrome_to_front(port)
            return True, f"Instagram dibuka di Chrome port {port}."
        except Exception as e:
            self._bring_chrome_to_front(port)
            return False, f"Gagal membuka URL di Chrome port {port}: {e}"

    def clear_suspend_alert(self, port):
        if port in self.port_data:
            with self.lock:
                self.port_data[port]["ig_suspended"] = False
                self.port_data[port]["suspend_url"] = None
            self._save_state()
        return True

    def clear_logs(self, port=None):
        with self.lock:
            if port is None:
                self.system_logs.clear()
                return
            if port in self.logs:
                self.logs[port].clear()
                log_path = os.path.join(LOGS_DIR, f"port_{port}.log")
                try:
                    open(log_path, "w", encoding="utf-8").close()
                except Exception:
                    pass

    def poll_port_prsocial_info(self, port):
        """Ambil username & saldo dompet PR.Social secara realtime via CDP Chrome."""
        listening = is_port_listening(port)
        with self.lock:
            self.port_data[port]["chrome_open"] = listening
        if not listening or websocket is None:
            return

        try:
            with urllib.request.urlopen(
                f"http://127.0.0.1:{port}/json", timeout=2.0
            ) as resp:
                raw_tabs = resp.read().decode("utf-8")
            tabs = json.loads(raw_tabs)
            sus_tab = next(
                (
                    t for t in tabs
                    if t.get("type") == "page"
                    and ("instagram.com/accounts/suspended" in (t.get("url") or "").lower() or "__coig_ufac" in (t.get("url") or "").lower())
                ),
                None,
            )
            if sus_tab:
                with self.lock:
                    self.port_data[port]["ig_suspended"] = True
                    self.port_data[port]["suspend_url"] = sus_tab.get("url")
            pr_tab = next(
                (t for t in tabs if t.get("type") == "page" and "pr.social" in (t.get("url") or "")),
                None,
            )
            if not pr_tab or not pr_tab.get("webSocketDebuggerUrl"):
                return

            ws = websocket.create_connection(pr_tab["webSocketDebuggerUrl"], timeout=2.5)
            try:
                now_ts = time.time()
                allow_fetch = (now_ts - self._last_frame_fetch_ts.get(port, 0.0)) >= 120.0
                allow_fetch_js = "true" if allow_fetch else "false"
                expr = f"""
                (async () => {{
                    try {{
                        const liveUser = (window.LIVE && window.LIVE.frame && window.LIVE.frame.user) || null;
                        let u = liveUser;
                        if (!u && {allow_fetch_js}) {{
                            const r = await fetch('/api/cabinet/frame', {{ credentials: 'include' }});
                            const f = r.ok ? await r.json() : null;
                            u = (f && f.user) || null;
                        }}
                        const page = (window.LIVE && window.LIVE.page) || {{}};
                        const accounts = Array.isArray(page.accounts) ? page.accounts.map(a => ({{
                            platform: a.platform,
                            username: a.username,
                            state: a.state
                        }})) : [];
                        return {{
                            url: location.href,
                            fetched: !liveUser && {allow_fetch_js},
                            username: u ? u.username : null,
                            balance: u && u.balance != null ? Number(u.balance) : null,
                            today_sum: page.today && page.today.sum != null ? Number(page.today.sum) : null,
                            today_tasks: page.today && page.today.tasks != null ? Number(page.today.tasks) : null,
                            accounts: accounts
                        }};
                    }} catch (e) {{
                        const u = (window.LIVE && window.LIVE.frame && window.LIVE.frame.user) || null;
                        return {{
                            url: location.href,
                            fetched: false,
                            username: u ? u.username : null,
                            balance: u && u.balance != null ? Number(u.balance) : null
                        }};
                    }}
                }})()
                """
                ws.send(json.dumps({
                    "id": 1,
                    "method": "Runtime.evaluate",
                    "params": {
                        "expression": expr,
                        "awaitPromise": True,
                        "returnByValue": True,
                    },
                }))
                while True:
                    resp = json.loads(ws.recv())
                    if resp.get("id") == 1:
                        val = resp.get("result", {}).get("result", {}).get("value")
                        if isinstance(val, dict):
                            if val.get("fetched"):
                                self._last_frame_fetch_ts[port] = time.time()
                            with self.lock:
                                st = self.port_data[port]
                                if val.get("username"):
                                    st["username"] = val["username"]
                                if val.get("balance") is not None:
                                    st["balance"] = val["balance"]
                                if val.get("today_sum") is not None:
                                    st["today_sum"] = val["today_sum"]
                                if val.get("today_tasks") is not None:
                                    st["today_tasks"] = val["today_tasks"]
                                if val.get("accounts"):
                                    st["linked_accounts"] = val["accounts"]
                                if val.get("url"):
                                    st["pr_url"] = val["url"]
                                st["last_balance_sync"] = now_str()
                            self._save_state()
                            self._record_daily_balance(port)
                        break
            finally:
                ws.close()
        except Exception:
            pass

    def refresh_all_balances(self):
        list(self._balance_pool.map(self.poll_port_prsocial_info, PORTS))

    def watchdog_loop(self):
        """
        Thread latar belakang nonstop:
        - Cek koneksi internet (auto-reconnect saat jaringan kembali).
        - Pastikan semua port dengan desired_running=True tetap berjalan (auto-restart jika mati).
        """
        self.sys_log("[WATCHDOG] Pengawas latar belakang aktif (Mode Start Manual).")
        prev_online = check_internet_online()
        self.network_online = prev_online

        while not self.stop_event.is_set():
            try:
                online = check_internet_online()
                if online != self.network_online:
                    self.network_online = online
                    if online:
                        self.sys_log("[WATCHDOG] Jaringan internet kembali PULIH! Memeriksa & menyambungkan ulang bot...")
                    else:
                        self.sys_log("[WATCHDOG] Koneksi internet TERPUTUS! Menunggu jaringan pulih untuk auto-reconnect...")

                if online:
                    os_map = self._scan_os_bot_pids()
                    with self.lock:
                        self.os_pids = os_map
                        candidates = []
                        for p, st in self.port_data.items():
                            proc = self.procs.get(p)
                            proc_alive = bool(proc and proc.poll() is None)
                            ext_pids = os_map.get(p, [])
                            alive = proc_alive or bool(ext_pids)
                            st["running"] = alive
                            st["pid"] = proc.pid if proc_alive else (ext_pids[0] if ext_pids else None)
                            st["chrome_open"] = is_port_listening(p)
                            if st["desired_running"] and not alive:
                                now_ts = time.time()
                                if now_ts - st["last_start_ts"] >= BASE_RETRY_DELAY and now_ts >= st.get("next_retry_ts", 0.0):
                                    candidates.append(p)
                    for p in candidates:
                        allow, delay = self._note_restart_attempt(p)
                        if not allow:
                            self.append_port_log(
                                p,
                                "[WATCHDOG] Auto-restart DIJEDA setelah gagal berulang. Perbaiki penyebabnya lalu klik 'Jalankan Port Terpilih' lagi.",
                            )
                            self.sys_log(
                                f"[WATCHDOG] Port {p}: auto-restart dijeda (gagal {MAX_CRASH_STREAK + 1}x berturut-turut). Lihat log port."
                            )
                            self._save_state()
                            continue
                        with self.lock:
                            self.port_data[p]["restart_count"] += 1
                            cnt = self.port_data[p]["restart_count"]
                        self.append_port_log(
                            p,
                            f"[WATCHDOG] Auto-reconnect/restart bot port {p} (percobaan #{cnt}, jeda berikutnya {delay:.0f}s)...",
                        )
                        self.start_port(p, manual=False)
                        time.sleep(1.0)
            except Exception as e:
                self.sys_log(f"[WATCHDOG] Error loop: {e}")

            self.stop_event.wait(5.0)

    def balance_poller_loop(self):
        """Thread polling saldo dompet & status Chrome setiap ~25 detik (baca window.LIVE tanpa spam API)."""
        while not self.stop_event.is_set():
            try:
                self.refresh_all_balances()
                if self._analytics_dirty:
                    self._analytics_dirty = False
                    self._save_analytics()
            except Exception:
                pass
            self.stop_event.wait(25.0)

    def get_snapshot(self):
        with self.lock:
            ports_list = []
            total_balance = 0.0
            total_sukses = 0
            active_count = 0
            for p in PORTS:
                st = dict(self.port_data[p])
                proc = self.procs.get(p)
                proc_alive = bool(proc and proc.poll() is None)
                ext_pids = self.os_pids.get(p, [])
                st["running"] = proc_alive or bool(ext_pids)
                st["pid"] = proc.pid if proc_alive else (ext_pids[0] if ext_pids else None)
                if st["running"]:
                    active_count += 1
                if isinstance(st["balance"], (int, float)):
                    total_balance += st["balance"]
                total_sukses += st["sukses"]
                ports_list.append(st)

            return {
                "ports": ports_list,
                "summary": {
                    "instance_name": INSTANCE_NAME,
                    "web_port": CURRENT_WEB_PORT,
                    "ports": list(PORTS),
                    "base_dir": BASE_DIR,
                    "total_balance": round(total_balance, 6),
                    "active_ports": active_count,
                    "total_ports": len(PORTS),
                    "total_sukses": total_sukses,
                    "network_online": self.network_online,
                    "autostart_installed": is_autostart_installed(),
                    "server_time": now_str(),
                },
                "bot_scripts": BOT_SCRIPTS,
            }

    def get_logs_payload(self, target="9222"):
        with self.lock:
            if target == "system":
                return {"target": "system", "lines": list(self.system_logs)}
            if target == "all":
                merged = list(self.system_logs)[-80:]
                for p in PORTS:
                    for ln in list(self.logs[p])[-60:]:
                        merged.append(f"[{p}] {ln}")
                return {"target": "all", "lines": merged[-350:]}
            try:
                p = int(target)
                return {"target": str(p), "lines": list(self.logs.get(p, []))}
            except ValueError:
                return {"target": target, "lines": []}

    def shutdown(self):
        self.stop_event.set()
        try:
            self._balance_pool.shutdown(wait=False, cancel_futures=True)
        except Exception:
            pass


SUPERVISOR = None


class DashboardHandler(BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        return

    def _send_json(self, data, status=HTTPStatus.OK):
        body = json.dumps(data, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def _read_json_body(self):
        length = int(self.headers.get("Content-Length", "0") or 0)
        if length <= 0:
            return {}
        raw = self.rfile.read(length).decode("utf-8", errors="replace")
        return json.loads(raw) if raw.strip() else {}

    def do_GET(self):
        parsed = urlparse(self.path)
        if parsed.path == "/" or parsed.path == "/index.html":
            if not os.path.exists(UI_FILE):
                self.send_error(HTTPStatus.NOT_FOUND, "dashboard_ui.html not found")
                return
            with open(UI_FILE, "rb") as f:
                html = f.read()
            self.send_response(HTTPStatus.OK)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(html)))
            self.end_headers()
            self.wfile.write(html)
            return

        if parsed.path == "/api/status":
            self._send_json(SUPERVISOR.get_snapshot())
            return

        if parsed.path == "/api/analytics":
            self._send_json(SUPERVISOR.get_analytics_payload())
            return

        if parsed.path == "/api/logs":
            qs = parse_qs(parsed.query)
            target = qs.get("port", ["9222"])[0]
            self._send_json(SUPERVISOR.get_logs_payload(target))
            return

        self.send_error(HTTPStatus.NOT_FOUND, "Not found")

    def do_POST(self):
        parsed = urlparse(self.path)
        data = self._read_json_body()

        if parsed.path == "/api/ports/start":
            ports = [int(p) for p in data.get("ports", [])]
            bot_script = data.get("bot_script")
            auto_switch = data.get("auto_switch")
            res = SUPERVISOR.start_ports(ports, bot_script=bot_script, auto_switch=auto_switch)
            self._send_json({"ok": True, "results": res})
            return

        if parsed.path == "/api/ports/stop":
            ports = [int(p) for p in data.get("ports", [])]
            res = SUPERVISOR.stop_ports(ports)
            self._send_json({"ok": True, "results": res})
            return

        if parsed.path == "/api/ports/chrome":
            port = int(data.get("port", 9222))
            ok, msg = SUPERVISOR.open_chrome_for_port(port)
            self._send_json({"ok": ok, "message": msg})
            return

        if parsed.path == "/api/ports/open_url":
            port = int(data.get("port", 9222))
            url = data.get("url")
            if not url:
                with SUPERVISOR.lock:
                    url = SUPERVISOR.port_data.get(port, {}).get("suspend_url") or "https://www.instagram.com/"
            ok, msg = SUPERVISOR.open_url_in_port_chrome(port, url)
            self._send_json({"ok": ok, "message": msg})
            return

        if parsed.path == "/api/ports/clear_suspend":
            port = int(data.get("port", 9222))
            SUPERVISOR.clear_suspend_alert(port)
            self._send_json({"ok": True})
            return

        if parsed.path == "/api/ports/open_all_chrome":
            results = {}
            for p in PORTS:
                ok, msg = SUPERVISOR.open_chrome_for_port(p)
                results[p] = {"ok": ok, "message": msg}
            self._send_json({"ok": True, "results": results})
            return

        if parsed.path == "/api/refresh_balances":
            SUPERVISOR.refresh_all_balances()
            self._send_json({"ok": True, "snapshot": SUPERVISOR.get_snapshot()})
            return

        if parsed.path == "/api/logs/clear":
            target = data.get("port", "9222")
            if target == "system":
                SUPERVISOR.clear_logs(None)
            elif target == "all":
                SUPERVISOR.clear_logs(None)
                for p in PORTS:
                    SUPERVISOR.clear_logs(p)
            else:
                SUPERVISOR.clear_logs(int(target))
            self._send_json({"ok": True})
            return

        if parsed.path == "/api/autostart":
            enable = bool(data.get("enable", True))
            ok, msg = install_autostart() if enable else remove_autostart()
            self._send_json({"ok": ok, "message": msg, "installed": is_autostart_installed()})
            return

        if parsed.path == "/api/shutdown":
            self._send_json({"ok": True, "message": "Server dashboard dimatikan."})
            if SERVER_INSTANCE is not None:
                threading.Thread(target=SERVER_INSTANCE.shutdown, daemon=True).start()
            return

        self.send_error(HTTPStatus.NOT_FOUND, "Not found")


SERVER_INSTANCE = None
_MUTEX_HANDLE = None


class ExclusiveHTTPServer(ThreadingHTTPServer):
    allow_reuse_address = False


def acquire_single_instance_mutex(web_port):
    """Cegah dua proses dashboard.py dari folder/port yang sama berjalan bersamaan."""
    global _MUTEX_HANDLE
    if os.name != "nt":
        return True
    try:
        import ctypes
        name = f"Local\\PRSocial_Dashboard_{INSTANCE_ID}_{web_port}"
        handle = ctypes.windll.kernel32.CreateMutexW(None, False, name)
        last_err = ctypes.windll.kernel32.GetLastError()
        _MUTEX_HANDLE = handle
        if last_err == 183:  # ERROR_ALREADY_EXISTS
            return False
    except Exception:
        pass
    return True


def open_desktop_app_window(url):
    """Buka UI sebagai jendela Desktop App mandiri (tanpa address bar/tab browser)."""
    app_profile = get_app_profile_dir(BASE_DIR)
    os.makedirs(app_profile, exist_ok=True)
    candidates = [
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        os.path.join(os.environ.get("LOCALAPPDATA", ""), r"Google\Chrome\Application\chrome.exe"),
    ]
    exe = next((p for p in candidates if p and os.path.exists(p)), None)
    if not exe:
        webbrowser.open(url)
        return

    args_list = [
        f"--app={url}",
        f"--user-data-dir={app_profile}",
        "--window-size=1360,860",
        "--new-window",
    ]
    launched = False
    if os.name == "nt":
        try:
            import ctypes
            rc = ctypes.windll.shell32.ShellExecuteW(
                None, "open", exe, subprocess.list2cmdline(args_list), None, 1
            )
            launched = rc > 32
        except Exception:
            launched = False
    if not launched:
        subprocess.Popen([exe] + args_list, close_fds=True)


def _dispatch_bot(bot_name, remaining_argv):
    """Jalankan bot secara internal saat dashboard dipaketkan sebagai EXE."""
    sys.argv = [bot_name] + remaining_argv
    if bot_name == "bot_prsocial.py":
        import bot_prsocial
        bot_prsocial.main()
    elif bot_name == "bot_tiktok.py":
        import bot_tiktok
        bot_tiktok.main()
    elif bot_name == "bot_x.py":
        import bot_x
        bot_x.main()
    else:
        raise SystemExit(f"Bot tidak dikenal: {bot_name}")


def _is_another_dashboard_running(web_port=None):
    """Cek apakah ada proses dashboard.py lain dari folder yang sama yang sedang berjalan."""
    if os.name != "nt":
        return False
    my_pid = os.getpid()
    base_norm = os.path.normcase(os.path.abspath(BASE_DIR))
    try:
        ps_cmd = (
            "Get-CimInstance Win32_Process -Filter \"Name='python.exe' OR Name='pythonw.exe'\" "
            "| Select-Object ProcessId,CommandLine | ConvertTo-Json -Compress"
        )
        res = subprocess.run(
            ["powershell", "-NoProfile", "-Command", ps_cmd],
            capture_output=True,
            text=True,
            timeout=5,
            creationflags=CREATE_NO_WINDOW,
        )
        raw = (res.stdout or "").strip()
        if not raw:
            return False
        items = json.loads(raw)
        if isinstance(items, dict):
            items = [items]
        for it in items:
            pid = int(it.get("ProcessId") or 0)
            cmd = (it.get("CommandLine") or "").lower()
            if pid and pid != my_pid and " -c " not in cmd and "--run-bot" not in cmd:
                if re.search(r'(?:^|[\s"\'\\/])dashboard\.py(?:$|[\s"\'])', cmd):
                    same_folder = base_norm in cmd
                    same_port = bool(web_port and f"--web-port {web_port}" in cmd)
                    if same_folder or same_port:
                        return True
    except Exception:
        pass
    return False


_CRASH_LOG_FILE = None


def _setup_crash_logging():
    """Aktifkan logging crash/exception ke file agar mati mendadak (terutama di pythonw) terlacak."""
    global _CRASH_LOG_FILE
    os.makedirs(LOGS_DIR, exist_ok=True)
    crash_path = os.path.join(LOGS_DIR, "dashboard_crash.log")
    sys_log_path = os.path.join(LOGS_DIR, "dashboard_system.log")
    try:
        _CRASH_LOG_FILE = open(crash_path, "a", encoding="utf-8")
        faulthandler.enable(file=_CRASH_LOG_FILE, all_threads=True)
    except Exception:
        pass

    def _write_err(prefix, exc_type, exc_value, exc_tb):
        if issubclass(exc_type, KeyboardInterrupt):
            return
        text = "".join(traceback.format_exception(exc_type, exc_value, exc_tb))
        stamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        try:
            with open(sys_log_path, "a", encoding="utf-8") as f:
                f.write(f"[{stamp}] {prefix}\n{text}\n")
        except Exception:
            pass

    sys.excepthook = lambda et, ev, tb: _write_err("[UNCAUGHT EXCEPTION]", et, ev, tb)
    if hasattr(threading, "excepthook"):
        threading.excepthook = lambda args: _write_err(
            f"[THREAD EXCEPTION: {getattr(args.thread, 'name', '?')}]",
            args.exc_type,
            args.exc_value,
            args.exc_traceback,
        )


def main():
    global SUPERVISOR, SERVER_INSTANCE, CURRENT_WEB_PORT
    _disable_windows_quick_edit()
    if len(sys.argv) >= 3 and sys.argv[1] == "--run-bot":
        _dispatch_bot(sys.argv[2], sys.argv[3:])
        return

    _setup_crash_logging()

    parser = argparse.ArgumentParser(description="PR.Social Multi-Port Desktop App & Dashboard")
    parser.add_argument("--host", default="127.0.0.1", help="Host bind (default: 127.0.0.1)")
    parser.add_argument("--web-port", type=int, default=DEFAULT_WEB_PORT, help=f"Port Web Dashboard (default: {DEFAULT_WEB_PORT})")
    parser.add_argument("--no-browser", action="store_true", help="Jangan buka jendela UI otomatis")
    parser.add_argument("--browser", action="store_true", help="Buka di tab browser biasa (bukan Desktop App)")
    parser.add_argument("--app", action="store_true", help="Buka sebagai Desktop App mandiri (default)")
    args = parser.parse_args()
    CURRENT_WEB_PORT = args.web_port

    url = f"http://{args.host}:{args.web_port}"

    # Cegah duplikasi proses dashboard untuk folder/port yang sama
    if not acquire_single_instance_mutex(args.web_port) or is_port_listening(args.web_port) or _is_another_dashboard_running(args.web_port):
        if not args.no_browser:
            if args.browser:
                webbrowser.open(url)
            else:
                open_desktop_app_window(url)
        return

    SUPERVISOR = PortSupervisor()
    threading.Thread(target=SUPERVISOR.watchdog_loop, daemon=True).start()
    threading.Thread(target=SUPERVISOR.balance_poller_loop, daemon=True).start()

    server = ExclusiveHTTPServer((args.host, args.web_port), DashboardHandler)
    SERVER_INSTANCE = server
    SUPERVISOR.sys_log(f"[DASHBOARD] Desktop App Server aktif di {url}")

    if not args.no_browser:
        opener = (lambda: webbrowser.open(url)) if args.browser else (lambda: open_desktop_app_window(url))
        threading.Timer(0.7, opener).start()

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        SUPERVISOR.sys_log("[DASHBOARD] Menghentikan server (KeyboardInterrupt)...")
    except Exception as e:
        SUPERVISOR.sys_log(f"[DASHBOARD] Server crash: {e}\n{traceback.format_exc()}")
    finally:
        SUPERVISOR.sys_log("[DASHBOARD] Server berhenti (cleanup).")
        SUPERVISOR.shutdown()
        server.server_close()


if __name__ == "__main__":
    main()
