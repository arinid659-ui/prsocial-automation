import os
import sys
import time
import socket
import json
import subprocess
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains

def is_port_listening(port=9222):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(1.0)
        return s.connect_ex(('127.0.0.1', port)) == 0

def ensure_chrome_ready(port=9222):
    if is_port_listening(port):
        print(f"[OK] Chrome sudah mendengarkan di port {port}.", flush=True)
        return True

    print(f"[INFO] Membuka Chrome di port {port}...", flush=True)
    chrome_bin = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
    profile_dir = r"C:\ChromeProfile"
    os.makedirs(profile_dir, exist_ok=True)

    cmd = [
        chrome_bin,
        f"--remote-debugging-port={port}",
        "--remote-allow-origins=*",
        f"--user-data-dir={profile_dir}",
        "https://pr.social/tasks"
    ]
    subprocess.Popen(cmd)

    for _ in range(12):
        time.sleep(1)
        if is_port_listening(port):
            print(f"[OK] Chrome siap di port {port}!", flush=True)
            return True
    return False

ensure_chrome_ready(9222)
time.sleep(1.5)

cached_driver = r"C:\Users\HP\.cache\selenium\chromedriver\win64\158.0.8127.88\chromedriver.exe"
service = Service(executable_path=cached_driver) if os.path.exists(cached_driver) else None

options = Options()
options.add_experimental_option("debuggerAddress", "127.0.0.1:9222")

driver = webdriver.Chrome(service=service, options=options) if service else webdriver.Chrome(options=options)
pr_window = None
for h in driver.window_handles:
    driver.switch_to.window(h)
    if "pr.social" in driver.current_url or "PR.SOCIAL" in driver.title:
        pr_window = h
        break

if not pr_window:
    driver.get("https://pr.social/tasks")
    time.sleep(3)
    pr_window = driver.current_window_handle
else:
    driver.switch_to.window(pr_window)

print(f"Current window: {driver.title} ({driver.current_url})", flush=True)

if "/tasks" not in driver.current_url or "my-tasks" in driver.current_url:
    print("Navigating to https://pr.social/tasks ...", flush=True)
    driver.get("https://pr.social/tasks")
    time.sleep(3)

print("Now at:", driver.current_url, flush=True)

# Klik platform TikTok
wait = WebDriverWait(driver, 10)
tiktok_btn = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'button.nrow[data-net="tiktok"]')))
print(f"Clicking TikTok button: {tiktok_btn.text.replace(chr(10), ' ')}", flush=True)
ActionChains(driver).move_to_element(tiktok_btn).click().perform()
time.sleep(2)

# Ambil daftar tugas TikTok
tasks = driver.execute_script("""
const rows = Array.from(document.querySelectorAll('button.trow, .trow'));
return rows.map(r => ({
    text: r.innerText.trim().replace(/\\n/g, ' '),
    dataRow: r.getAttribute('data-row'),
    outerHTML: r.outerHTML
}));
""")

print(f"Total TikTok tasks found: {len(tasks)}", flush=True)
with open("d:/automation1/tiktok_tasks.json", "w", encoding="utf-8") as f:
    json.dump(tasks, f, indent=2)

for i, t in enumerate(tasks[:5]):
    print(f"[{i+1}] {t['text']}", flush=True)

# Klik tugas Ikuti di TikTok pertama
follow_task = driver.find_elements(By.XPATH, "//button[contains(@class, 'trow') and .//b[contains(text(), 'Ikuti di TikTok')]]")
if follow_task:
    print("\nClicking first 'Ikuti di TikTok' task...", flush=True)
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", follow_task[0])
    follow_task[0].click()
    time.sleep(2)

    # Ambil detail panel kolom 3
    detail = driver.find_element(By.CSS_SELECTOR, 'aside.card.s-task, .s-task').text
    print("\n--- DETAIL PANEL TIKTOK TASK ---", flush=True)
    print(detail, flush=True)

    panel_dom = driver.execute_script("""
    const panel = document.querySelector('aside.card.s-task, .s-task');
    return panel ? panel.outerHTML : '';
    """)
    with open("d:/automation1/tiktok_detail_panel.html", "w", encoding="utf-8") as f:
        f.write(panel_dom)

    # Sekarang kita uji klik tombol 'Mulai' di TikTok task!
    mulai_btn = driver.find_elements(By.CSS_SELECTOR, 'button[data-go="start"]')
    if mulai_btn:
        print("\n[TEST] Menekan tombol 'Mulai' pada tugas TikTok...", flush=True)
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", mulai_btn[0])
        ActionChains(driver).move_to_element(mulai_btn[0]).click().perform()
        time.sleep(3)

        detail_after_start = driver.find_element(By.CSS_SELECTOR, 'aside.card.s-task, .s-task').text
        print("\n--- DETAIL PANEL TIKTOK SETELAH MULAI ---", flush=True)
        print(detail_after_start, flush=True)

        after_start_dom = driver.execute_script("""
        const panel = document.querySelector('aside.card.s-task, .s-task');
        return panel ? panel.outerHTML : '';
        """)
        with open("d:/automation1/tiktok_after_start.html", "w", encoding="utf-8") as f:
            f.write(after_start_dom)

driver.save_screenshot("d:/automation1/tiktok_live_test.png")
print("\nSaved screenshot to d:/automation1/tiktok_live_test.png", flush=True)
