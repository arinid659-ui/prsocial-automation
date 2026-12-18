import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

options = Options()
options.add_experimental_option("debuggerAddress", "127.0.0.1:9222")

driver = webdriver.Chrome(options=options)

# 1. Cari tab PR.SOCIAL
pr_window = None
for h in driver.window_handles:
    driver.switch_to.window(h)
    if "pr.social" in driver.current_url or "PR.SOCIAL" in driver.title:
        pr_window = h
        break

if not pr_window:
    print("[ERROR] Tab PR.SOCIAL tidak ditemukan!")
    exit(1)

driver.switch_to.window(pr_window)
print(f"[LIVE TEST] Aktif di: {driver.title} ({driver.current_url})")

wait = WebDriverWait(driver, 10)

# STEP 1: Di box platform, cari dan klik Instagram
print("\n--- STEP 1: Klik Platform Instagram ---")
ig_button = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'button.nrow[data-net="instagram"]')))
ig_button.click()
time.sleep(2)
driver.save_screenshot("d:/automation1/step1_instagram_clicked.png")
print("[STEP 1 OK] Tombol platform Instagram diklik. Screenshot: step1_instagram_clicked.png")

# STEP 2: Di panel detail (box ikuti di instagram), klik tombol Mulai
print("\n--- STEP 2: Tekan Tombol Mulai ---")
# Cek apakah ada tugas yang sudah terpilih di panel kanan, atau klik baris tugas Instagram dulu
detail_panel = driver.find_elements(By.CSS_SELECTOR, 'aside.card.s-task, .s-task')
start_btns = driver.find_elements(By.CSS_SELECTOR, 'button[data-go="start"]')

if not start_btns:
    print("[INFO] Memilih baris tugas Instagram di kolom tengah terlebih dahulu...")
    trow = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(@class, 'trow') and .//b[contains(text(), 'Ikuti di Instagram')]]")))
    trow.click()
    time.sleep(2)
    start_btns = driver.find_elements(By.CSS_SELECTOR, 'button[data-go="start"]')

if start_btns:
    print(f"Ditemukan tombol Mulai: '{start_btns[0].text}'")
    start_btns[0].click()
    time.sleep(3)
    driver.save_screenshot("d:/automation1/step2_mulai_clicked.png")
    print("[STEP 2 OK] Tombol Mulai ditekan. Screenshot: step2_mulai_clicked.png")
else:
    print("[NOTE] Tombol Mulai mungkin sudah ditekan atau tugas sedang berjalan.")

# STEP 3: Inspeksi elemen di dalam 'Buka profil dan ikuti' (link dan kotak kecil)
print("\n--- STEP 3: Inspeksi Kotak Kecil di Sebelah Link Instagram ---")
lrow_info = driver.execute_script("""
const lrow = document.querySelector('.lrow, .stp');
const qbLinks = Array.from(document.querySelectorAll('.lrow a, .lrow button, a.qb, [data-go="do-open"]'));
return {
    lrowHTML: lrow ? lrow.outerHTML : null,
    links: qbLinks.map(el => ({
        tag: el.tagName,
        className: el.className,
        href: el.getAttribute('href'),
        dataGo: el.getAttribute('data-go'),
        ariaLabel: el.getAttribute('aria-label'),
        outerHTML: el.outerHTML
    }))
};
""")
import json
print("Struktur Kotak Link:")
print(json.dumps(lrow_info, indent=2))

# Simpan handle jendela saat ini
initial_handles = set(driver.window_handles)

# STEP 4: Klik kotak kecil di sebelah link Instagram
print("\n--- STEP 4: Klik Kotak Kecil (Tombol Open Tab Baru) ---")
# Kotak kecil adalah a.qb[data-go="do-open"] atau a[data-go="do-open"]
qb_btn = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'a.qb[data-go="do-open"], a[data-go="do-open"]')))
print(f"Mengklik kotak kecil: {qb_btn.get_attribute('outerHTML')}")
qb_btn.click()
time.sleep(3)

# STEP 5: Pindah ke tab Instagram
print("\n--- STEP 5: Berpindah ke Tab Instagram & Screenshot ---")
WebDriverWait(driver, 10).until(lambda d: len(set(d.window_handles) - initial_handles) > 0)
new_window = list(set(driver.window_handles) - initial_handles)[0]
driver.switch_to.window(new_window)
print(f"[OK] Di tab Instagram: {driver.current_url} | Title: {driver.title}")
driver.save_screenshot("d:/automation1/step3_instagram_opened.png")

# STEP 6: Klik tombol Follow di Instagram jika belum following
print("\n--- STEP 6: Klik Tombol Follow di Instagram ---")
time.sleep(2)
following = driver.find_elements(By.XPATH, "//button[contains(., 'Following') or contains(., 'Mengikuti')]")
if following:
    print("[INFO] Akun sudah di-follow sebelumnya.")
else:
    follow_btns = driver.find_elements(By.XPATH, "//button[.//div[text()='Follow' or text()='Ikuti'] or text()='Follow' or text()='Ikuti']")
    if follow_btns:
        follow_btns[0].click()
        print("[SUCCESS] Tombol Follow di Instagram berhasil diklik!")
        time.sleep(2)
        driver.save_screenshot("d:/automation1/step4_after_follow.png")
    else:
        print("[WARNING] Tombol Follow tidak ditemukan di halaman ini.")

# STEP 7: Tutup tab Instagram dan kembali ke PR.SOCIAL
print("\n--- STEP 7: Tutup Tab Instagram & Kembali ke PR.SOCIAL ---")
driver.close()
driver.switch_to.window(pr_window)
time.sleep(2)
driver.save_screenshot("d:/automation1/step5_back_to_prsocial.png")

# STEP 8: Klik tombol Periksa / Konfirmasi follow
print("\n--- STEP 8: Klik Tombol Konfirmasi / Periksa Follow ---")
check_btn = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'button[data-go="apicheck"]')))
print(f"Tombol konfirmasi: '{check_btn.text}' ({check_btn.get_attribute('outerHTML')})")
check_btn.click()
time.sleep(4)
driver.save_screenshot("d:/automation1/step6_after_apicheck.png")
print("[TEST SELESAI] Semua tahapan telah dieksekusi secara live dengan sukses!")
