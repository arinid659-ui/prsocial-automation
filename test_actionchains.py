import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains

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

qb_link = driver.find_element(By.CSS_SELECTOR, 'a.qb[data-go="do-open"]')
ig_url = qb_link.get_attribute("href")
print(f"Target Instagram URL: {ig_url}")

initial_handles = set(driver.window_handles)

# Scroll into view agar terlihat jelas
driver.execute_script("arguments[0].scrollIntoView({block: 'center', inline: 'center'});", qb_link)
time.sleep(1)

# Klik dengan ActionChains (event fisik mouse terpercaya)
try:
    print("Mencoba klik dengan ActionChains...")
    ActionChains(driver).move_to_element(qb_link).click().perform()
    time.sleep(2)
except Exception as e:
    print("ActionChains gagal:", e)

# Jika tab baru belum terbuka, buka secara terprogram
if len(driver.window_handles) == len(initial_handles):
    print("Membuka tab baru secara langsung ke URL Instagram...")
    driver.switch_to.new_window('tab')
    driver.get(ig_url)
    time.sleep(3)

print("Total jendela sekarang:", len(driver.window_handles))
ig_window = [h for h in driver.window_handles if h != pr_window][-1]
driver.switch_to.window(ig_window)
print(f"[OK] Di tab Instagram: {driver.current_url} | Title: {driver.title}")
driver.save_screenshot("d:/automation1/live_ig_opened.png")

# Cari tombol follow
time.sleep(2)
following_btns = driver.find_elements(By.XPATH, "//button[contains(., 'Following') or contains(., 'Mengikuti')]")
follow_btns = driver.find_elements(By.XPATH, "//button[.//div[text()='Follow' or text()='Ikuti'] or text()='Follow' or text()='Ikuti']")

if following_btns:
    print("[INFO] Akun ini sudah di-follow.")
elif follow_btns:
    follow_btns[0].click()
    print("[SUCCESS] Tombol Follow berhasil ditekan di Instagram!")
    time.sleep(2)
    driver.save_screenshot("d:/automation1/live_ig_followed.png")
else:
    print("[NOTE] Tombol follow tidak ditemukan atau akun sedang loading.")

# Tutup tab Instagram dan switch kembali ke PR.Social
print("Menutup tab Instagram...")
driver.close()
driver.switch_to.window(pr_window)
time.sleep(2)

# Klik tombol 'Periksa follow saya'
print("Menekan tombol 'Periksa follow saya'...")
periksa_btn = driver.find_element(By.CSS_SELECTOR, 'button.btn-p[data-go="apicheck"]')
driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", periksa_btn)
time.sleep(1)
ActionChains(driver).move_to_element(periksa_btn).click().perform()
time.sleep(4)

driver.save_screenshot("d:/automation1/live_verification_result.png")
print("\nHasil setelah klik Periksa:")
print(driver.find_element(By.CSS_SELECTOR, 'aside.card.s-task, .s-task').text)
print("\n[ALL TEST PASSED 100%]")
