from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import time
import json

options = Options()
options.add_experimental_option("debuggerAddress", "127.0.0.1:9222")

driver = webdriver.Chrome(options=options)
for h in driver.window_handles:
    driver.switch_to.window(h)
    if "pr.social" in driver.current_url:
        break

print("URL:", driver.current_url)

# Step 1: Di box platform, cari dan klik Instagram
ig_btn = driver.find_element(By.CSS_SELECTOR, 'button.nrow[data-net="instagram"]')
print("Clicking Instagram platform button:", ig_btn.text.replace("\n", " "))
ig_btn.click()
time.sleep(2)

# Check active task in detail box (Column 3)
detail_text = driver.find_element(By.CSS_SELECTOR, 'aside.card.s-task, .s-task').text
print("\nDetail box before Mulai:\n", detail_text)

# Step 2: Tekan tombol Mulai di bawah
mulai_btn = driver.find_element(By.CSS_SELECTOR, 'button[data-go="start"]')
print("\nClicking Mulai button:", mulai_btn.text)
mulai_btn.click()
time.sleep(3)

# Dump what changed in the detail box!
detail_after = driver.find_element(By.CSS_SELECTOR, 'aside.card.s-task, .s-task').text
print("\nDetail box after Mulai:\n", detail_after)

# Inspect links in the detail box
links_info = driver.execute_script("""
const links = Array.from(document.querySelectorAll('aside.card.s-task a, aside.card.s-task button, .s-task a, .s-task button'));
return links.map(el => ({
    tag: el.tagName,
    className: el.className,
    text: el.innerText.trim(),
    href: el.getAttribute('href'),
    dataGo: el.getAttribute('data-go'),
    outerHTML: el.outerHTML
}));
""")

with open("d:/automation1/links_after_mulai.json", "w", encoding="utf-8") as f:
    json.dump(links_info, f, indent=2)

print("\nSaved links_after_mulai.json successfully!")
driver.save_screenshot("d:/automation1/after_mulai_view.png")
