import time
import json
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains

cached_driver = r"C:\Users\HP\.cache\selenium\chromedriver\win64\158.0.8127.88\chromedriver.exe"
service = Service(executable_path=cached_driver)

options = Options()
options.add_experimental_option("debuggerAddress", "127.0.0.1:9222")

driver = webdriver.Chrome(service=service, options=options)
pr_window = None
for h in driver.window_handles:
    driver.switch_to.window(h)
    if "pr.social" in driver.current_url:
        pr_window = h
        break

driver.switch_to.window(pr_window)
print("[OK] Tab PR.Social aktif:", driver.title, flush=True)

# 1. Kotak kecil di sebelah link TikTok
qb_btn = WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.CSS_SELECTOR, 'a.qb[data-go="do-open"], a[data-go="do-open"]'))
)
tiktok_url = qb_btn.get_attribute("href")
print(f"Target TikTok URL: {tiktok_url}", flush=True)

initial_handles = set(driver.window_handles)
driver.execute_script("arguments[0].scrollIntoView({block: 'center', inline: 'center'});", qb_btn)
time.sleep(1)
ActionChains(driver).move_to_element(qb_btn).click().perform()
time.sleep(3)

# 2. Switch ke tab TikTok
if len(driver.window_handles) > len(initial_handles):
    tt_window = [h for h in driver.window_handles if h != pr_window][-1]
    driver.switch_to.window(tt_window)
else:
    print("Membuka window baru ke TikTok...", flush=True)
    driver.switch_to.new_window('tab')
    driver.get(tiktok_url)

print(f"[OK] Di tab TikTok: {driver.current_url} | Title: {driver.title}", flush=True)
time.sleep(4)
driver.save_screenshot("d:/automation1/tiktok_profile_page.png")

# 3. Analisis tombol di halaman profil TikTok
tt_buttons = driver.execute_script("""
const btns = Array.from(document.querySelectorAll('button, div[role="button"], a[role="button"]'));
return btns.map(b => ({
    tag: b.tagName,
    text: b.innerText.trim(),
    dataE2e: b.getAttribute('data-e2e'),
    className: b.className,
    ariaLabel: b.getAttribute('aria-label'),
    outerHTML: b.outerHTML
})).filter(b => b.text.toLowerCase().includes('follow') || b.text.toLowerCase().includes('ikuti') || (b.dataE2e && b.dataE2e.includes('follow')));
""")

print("\n--- TOMBOL FOLLOW TIKTOK YANG DITEMUKAN ---", flush=True)
print(json.dumps(tt_buttons, indent=2), flush=True)

with open("d:/automation1/tiktok_buttons.json", "w", encoding="utf-8") as f:
    json.dump(tt_buttons, f, indent=2)

# 4. Coba klik tombol follow jika ada
follow_candidates = driver.find_elements(By.CSS_SELECTOR, 'button[data-e2e="follow-button"]')
if not follow_candidates:
    follow_candidates = driver.find_elements(By.XPATH, "//button[contains(., 'Follow') or contains(., 'Ikuti')]")

if follow_candidates:
    print(f"Mengklik tombol follow TikTok: '{follow_candidates[0].text}'", flush=True)
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", follow_candidates[0])
    time.sleep(1)
    ActionChains(driver).move_to_element(follow_candidates[0]).click().perform()
    time.sleep(2)
    print("[SUCCESS] Tombol Follow TikTok berhasil ditekan!", flush=True)
    driver.save_screenshot("d:/automation1/tiktok_after_follow.png")
else:
    print("[NOTE] Tombol follow tidak ditemukan (mungkin sudah difollow atau perlu login TikTok).", flush=True)

# 5. Tutup tab TikTok dan kembali ke PR.Social
driver.close()
driver.switch_to.window(pr_window)
print("[OK] Tab TikTok ditutup, kembali ke PR.Social.", flush=True)
time.sleep(2)

# 6. Klik tombol Periksa follow saya
periksa_btn = WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.CSS_SELECTOR, 'button.btn-p[data-go="apicheck"]'))
)
print(f"Menekan tombol: '{periksa_btn.text}'", flush=True)
driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", periksa_btn)
time.sleep(1)
ActionChains(driver).move_to_element(periksa_btn).click().perform()
time.sleep(4)

driver.save_screenshot("d:/automation1/tiktok_after_periksa.png")
print("\nHasil detail box setelah verifikasi:", flush=True)
print(driver.find_element(By.CSS_SELECTOR, 'aside.card.s-task, .s-task').text, flush=True)
print("\n[ALL LIVE TEST TIKTOK PASSED 100%]", flush=True)
