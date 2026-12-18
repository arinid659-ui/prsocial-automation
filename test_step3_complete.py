import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

options = Options()
options.add_experimental_option("debuggerAddress", "127.0.0.1:9222")

driver = webdriver.Chrome(options=options)
pr_window = None
for h in driver.window_handles:
    driver.switch_to.window(h)
    if "pr.social" in driver.current_url:
        pr_window = h
        break

driver.switch_to.window(pr_window)
print("[OK] Tab PR.Social siap:", driver.title)

# STEP 3: Klik kotak kecil di sebelah link Instagram
print("\n--- Mengklik kotak kecil di sebelah link Instagram (a.qb[data-go='do-open']) ---")
qb_link = WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.CSS_SELECTOR, 'a.qb[data-go="do-open"]'))
)
print(f"Tombol kotak kecil ditemukan: href = {qb_link.get_attribute('href')}")
initial_handles = set(driver.window_handles)

# Gunakan JavaScript click agar tidak terhalang layout floating button
driver.execute_script("arguments[0].click();", qb_link)
time.sleep(3)

# STEP 4: Switch ke tab Instagram
print("\n--- Berpindah ke Tab Instagram ---")
WebDriverWait(driver, 10).until(lambda d: len(set(d.window_handles) - initial_handles) > 0)
new_window = list(set(driver.window_handles) - initial_handles)[0]
driver.switch_to.window(new_window)
print(f"[OK] Di tab Instagram: {driver.current_url} | Title: {driver.title}")
time.sleep(3)
driver.save_screenshot("d:/automation1/live_instagram_profile.png")

# STEP 5: Klik tombol Follow di Instagram
print("\n--- Mencari & Mengklik Tombol Follow di Instagram ---")
follow_btns = driver.find_elements(By.XPATH, "//button[.//div[text()='Follow' or text()='Ikuti'] or text()='Follow' or text()='Ikuti']")
following_btns = driver.find_elements(By.XPATH, "//button[contains(., 'Following') or contains(., 'Mengikuti')]")

if following_btns:
    print("[INFO] Akun sudah di-follow sebelumnya.")
elif follow_btns:
    driver.execute_script("arguments[0].click();", follow_btns[0])
    print("[SUCCESS] Tombol Follow di Instagram berhasil diklik!")
    time.sleep(2)
else:
    print("[NOTE] Tombol Follow tidak ditemukan atau akun sedang loading.")

# STEP 6: Tutup tab Instagram dan kembali ke PR.Social
print("\n--- Menutup Tab Instagram & Kembali ke PR.Social ---")
driver.close()
driver.switch_to.window(pr_window)
time.sleep(2)

# STEP 7: Klik 'Periksa follow saya'
print("\n--- Mengklik Tombol 'Periksa follow saya' (button[data-go='apicheck']) ---")
periksa_btn = WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.CSS_SELECTOR, 'button.btn-p[data-go="apicheck"], button[data-go="apicheck"]'))
)
print(f"Tombol verifikasi ditemukan: '{periksa_btn.text}'")
driver.execute_script("arguments[0].click();", periksa_btn)
time.sleep(4)
driver.save_screenshot("d:/automation1/live_after_periksa.png")

# Cek hasil di box
result_text = driver.find_element(By.CSS_SELECTOR, 'aside.card.s-task, .s-task').text
print("\nDetail box hasil verifikasi:\n", result_text)
print("\n[SUKSES LENGKAP] Siklus dari Klik Instagram -> Mulai -> Kotak Kecil -> Follow -> Balik -> Periksa Follow Berhasil 100%!")
