"""
Live test TikTok - Step by step dengan screenshot setiap langkah
"""
import os, time, json
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains

SCREENSHOT_DIR = "d:/automation1"
cached_driver = r"C:\Users\HP\.cache\selenium\chromedriver\win64\158.0.8127.88\chromedriver.exe"
service = Service(executable_path=cached_driver) if os.path.exists(cached_driver) else None

options = Options()
options.add_experimental_option("debuggerAddress", "127.0.0.1:9222")
driver = webdriver.Chrome(service=service, options=options)
wait = WebDriverWait(driver, 15)

def ss(name):
    path = f"{SCREENSHOT_DIR}/{name}.png"
    driver.save_screenshot(path)
    print(f"[SCREENSHOT] {path}", flush=True)
    return path

# --- Temukan tab PR.Social ---
pr_window = None
for h in driver.window_handles:
    driver.switch_to.window(h)
    if "pr.social" in driver.current_url:
        pr_window = h
        break

if not pr_window:
    driver.get("https://pr.social/tasks")
    time.sleep(3)
    pr_window = driver.current_window_handle
else:
    driver.switch_to.window(pr_window)
    if "/tasks" not in driver.current_url:
        driver.get("https://pr.social/tasks")
        time.sleep(3)

print(f"[1] Tab PR.Social: {driver.title} | {driver.current_url}", flush=True)
ss("tiktok_step0_initial_state")

# ==== STEP 1: Klik platform TikTok ====
print("\n[STEP 1] Klik platform TikTok...", flush=True)
try:
    tiktok_btn = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'button.nrow[data-net="tiktok"]')))
    print(f"   Tombol TikTok ditemukan: '{tiktok_btn.text.strip()}'", flush=True)
    driver.execute_script("arguments[0].scrollIntoView({block:'center'});", tiktok_btn)
    # Pastikan klik hanya jika belum aktif
    if "on" not in tiktok_btn.get_attribute("class"):
        ActionChains(driver).move_to_element(tiktok_btn).click().perform()
        print("   Platform TikTok aktif.", flush=True)
        time.sleep(2)
    else:
        print("   Platform TikTok sudah aktif.", flush=True)
except Exception as e:
    print(f"   [ERROR] {e}", flush=True)
ss("tiktok_step1_platform_selected")

# ==== STEP 2: Klik tugas 'Ikuti di TikTok' pertama ====
print("\n[STEP 2] Memilih tugas 'Ikuti di TikTok' pertama...", flush=True)
try:
    tasks = driver.find_elements(By.XPATH, "//button[contains(@class, 'trow') and .//b[contains(text(), 'Ikuti di TikTok')]]")
    if not tasks:
        tasks = driver.find_elements(By.CSS_SELECTOR, "button.trow")
    if tasks:
        t = tasks[0]
        print(f"   Tugas ditemukan: '{t.text.replace(chr(10), ' ')}'", flush=True)
        driver.execute_script("arguments[0].scrollIntoView({block:'center'});", t)
        t.click()
        time.sleep(2)
        print("   Tugas diklik!", flush=True)
    else:
        print("   [WARNING] Tidak ada tugas TikTok!", flush=True)
except Exception as e:
    print(f"   [ERROR] {e}", flush=True)
ss("tiktok_step2_task_selected")

# ==== STEP 3: Klik tombol Mulai ====
print("\n[STEP 3] Menekan tombol 'Mulai'...", flush=True)
try:
    mulai_btn = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'button[data-go="start"]')))
    mulai_text = mulai_btn.text.strip()
    print(f"   Tombol ditemukan: '{mulai_text}'", flush=True)
    driver.execute_script("arguments[0].scrollIntoView({block:'center'});", mulai_btn)
    time.sleep(0.5)
    ActionChains(driver).move_to_element(mulai_btn).click().perform()
    print("   Tombol 'Mulai' diklik!", flush=True)
    time.sleep(3)
except Exception as e:
    print(f"   [ERROR] {e}", flush=True)
ss("tiktok_step3_mulai_clicked")

# Ambil detail panel setelah mulai
detail_text = ""
try:
    detail_text = driver.find_element(By.CSS_SELECTOR, 'aside.card.s-task, .s-task').text
    print(f"\n   Detail panel:\n{detail_text}", flush=True)
except:
    pass

# ==== STEP 4: Ambil URL TikTok dan klik kotak kecil ====
print("\n[STEP 4] Mencari kotak kecil (a.qb) di sebelah link TikTok...", flush=True)
initial_handles = set(driver.window_handles)
tiktok_url = None
try:
    # Ambil link TikTok dari DOM
    link_data = driver.execute_script("""
    const qb = document.querySelector('a.qb[data-go="do-open"], a[data-go="do-open"]');
    const link = document.querySelector('a[data-go="do-open"]');
    return {
        qb_href: qb ? qb.getAttribute('href') : null,
        qb_html: qb ? qb.outerHTML : null,
        link_href: link ? link.getAttribute('href') : null,
        link_text: link ? link.innerText.trim() : null
    };
    """)
    print(f"   Link data: {json.dumps(link_data, indent=2)}", flush=True)
    tiktok_url = link_data.get('qb_href') or link_data.get('link_href')

    qb_btn = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, 'a.qb[data-go="do-open"], a[data-go="do-open"]')))
    print(f"   Kotak kecil ditemukan, URL: {tiktok_url}", flush=True)
    driver.execute_script("arguments[0].scrollIntoView({block:'center', inline:'center'});", qb_btn)
    time.sleep(1)
    ActionChains(driver).move_to_element(qb_btn).click().perform()
    print("   Kotak kecil diklik!", flush=True)
    time.sleep(3)
except Exception as e:
    print(f"   [ERROR] {e}", flush=True)
ss("tiktok_step4_qb_clicked")

# ==== STEP 5: Pindah ke tab TikTok ====
print("\n[STEP 5] Pindah ke tab TikTok...", flush=True)
tt_window = None
try:
    new_handles = set(driver.window_handles) - initial_handles
    if new_handles:
        tt_window = list(new_handles)[-1]
        driver.switch_to.window(tt_window)
        print(f"   Tab baru ditemukan! URL: {driver.current_url}", flush=True)
    elif tiktok_url:
        print("   Tidak ada tab baru, membuka manual...", flush=True)
        driver.switch_to.new_window('tab')
        driver.get(tiktok_url)
        tt_window = driver.current_window_handle
        print(f"   Navigasi ke: {driver.current_url}", flush=True)
    
    time.sleep(5)
    print(f"   TikTok URL sekarang: {driver.current_url}", flush=True)
    print(f"   TikTok Title: {driver.title}", flush=True)
except Exception as e:
    print(f"   [ERROR] {e}", flush=True)
ss("tiktok_step5_tiktok_page")

# ==== STEP 6: Analisis tombol Follow di halaman TikTok ====
print("\n[STEP 6] Analisis DOM tombol Follow di TikTok...", flush=True)
try:
    buttons_info = driver.execute_script("""
    const all = Array.from(document.querySelectorAll('button, [role="button"]'));
    return all.map(b => ({
        tag: b.tagName,
        text: (b.innerText || b.textContent || '').trim().substring(0,80),
        dataE2e: b.getAttribute('data-e2e'),
        className: b.className.substring(0,100),
        ariaLabel: b.getAttribute('aria-label'),
        id: b.id,
        outerHTML: b.outerHTML.substring(0,300)
    })).filter(b => 
        b.text.toLowerCase().includes('follow') ||
        b.text.toLowerCase().includes('ikuti') ||
        (b.dataE2e && b.dataE2e.toLowerCase().includes('follow')) ||
        (b.ariaLabel && b.ariaLabel.toLowerCase().includes('follow'))
    );
    """)
    print(f"   Tombol Follow ditemukan: {len(buttons_info)} buah", flush=True)
    for i, b in enumerate(buttons_info):
        print(f"   [{i}] tag={b['tag']} text='{b['text']}' data-e2e='{b['dataE2e']}' class='{b['className'][:60]}'", flush=True)
        print(f"       HTML: {b['outerHTML'][:200]}", flush=True)
    
    with open("d:/automation1/tiktok_follow_buttons.json", "w", encoding="utf-8") as f:
        json.dump(buttons_info, f, indent=2, ensure_ascii=False)
    print("   Disimpan ke tiktok_follow_buttons.json", flush=True)
except Exception as e:
    print(f"   [ERROR] {e}", flush=True)

# ==== STEP 7: Klik tombol Follow TikTok ====
print("\n[STEP 7] Menekan tombol Follow di TikTok...", flush=True)
try:
    # Cek dulu apakah sudah following
    already_following = driver.find_elements(By.XPATH, "//button[contains(., 'Following') or contains(., 'Mengikuti')]")
    if already_following:
        print("   [INFO] Sudah following akun ini. Lanjut...", flush=True)
    else:
        # Coba data-e2e="follow-button" dulu (selector TikTok resmi)
        follow_btns = driver.find_elements(By.CSS_SELECTOR, 'button[data-e2e="follow-button"]')
        if not follow_btns:
            # Fallback ke teks
            follow_btns = driver.find_elements(By.XPATH, "//button[normalize-space(text())='Follow' or normalize-space(text())='Ikuti']")
        if not follow_btns:
            # Fallback lebih luas
            follow_btns = driver.find_elements(By.XPATH, "//button[.//span[text()='Follow'] or .//div[text()='Follow']]")
        
        if follow_btns:
            fb = follow_btns[0]
            print(f"   Tombol Follow ditemukan: '{fb.text}' | data-e2e={fb.get_attribute('data-e2e')}", flush=True)
            driver.execute_script("arguments[0].scrollIntoView({block:'center'});", fb)
            time.sleep(1)
            ActionChains(driver).move_to_element(fb).click().perform()
            print("   [SUKSES] Tombol Follow TikTok berhasil diklik!", flush=True)
            time.sleep(3)
            ss("tiktok_step7_follow_clicked")
        else:
            print("   [WARNING] Tombol Follow tidak ditemukan!", flush=True)
            ss("tiktok_step7_follow_notfound")
except Exception as e:
    print(f"   [ERROR] {e}", flush=True)

# ==== STEP 8: Kembali ke PR.Social ====
print("\n[STEP 8] Menutup tab TikTok dan kembali ke PR.Social...", flush=True)
try:
    if tt_window:
        driver.close()
    driver.switch_to.window(pr_window)
    print(f"   Kembali ke: {driver.current_url}", flush=True)
    time.sleep(2)
except Exception as e:
    print(f"   [ERROR] {e}", flush=True)
ss("tiktok_step8_back_prsocial")

# ==== STEP 9: Klik tombol Periksa follow saya ====
print("\n[STEP 9] Menekan tombol 'Periksa follow saya'...", flush=True)
try:
    periksa_btn = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, 'button[data-go="apicheck"]')))
    print(f"   Tombol ditemukan: '{periksa_btn.text}'", flush=True)
    driver.execute_script("arguments[0].scrollIntoView({block:'center'});", periksa_btn)
    time.sleep(1)
    ActionChains(driver).move_to_element(periksa_btn).click().perform()
    print("   [SUKSES] 'Periksa follow saya' diklik!", flush=True)
    time.sleep(5)
except Exception as e:
    print(f"   [ERROR] {e}", flush=True)
ss("tiktok_step9_periksa_clicked")

# ==== Hasil Akhir ====
print("\n[STEP 10] Hasil verifikasi:", flush=True)
try:
    result = driver.find_element(By.CSS_SELECTOR, 'aside.card.s-task, .s-task').text
    print(result, flush=True)
except Exception as e:
    print(f"   [ERROR] {e}", flush=True)
ss("tiktok_step10_final_result")

print("\n========================================", flush=True)
print("LIVE TEST TIKTOK SELESAI!", flush=True)
print("========================================", flush=True)
