from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import json

options = Options()
options.add_experimental_option("debuggerAddress", "127.0.0.1:9222")

driver = webdriver.Chrome(options=options)
for h in driver.window_handles:
    driver.switch_to.window(h)
    if "pr.social" in driver.current_url:
        break

print("Active window:", driver.title, driver.current_url)

# Step 1: Click Instagram filter: button[data-net="instagram"]
ig_btn = driver.find_element(By.CSS_SELECTOR, 'button.nrow[data-net="instagram"]')
print("Found Instagram button:", ig_btn.text.replace("\n", " "))
ig_btn.click()
time.sleep(2)

# Step 2: Inspect task items in column 2
tasks_data = driver.execute_script("""
const items = Array.from(document.querySelectorAll('.t-item, .task-item, .card, [class*="item"], button, div')).filter(el => {
    return el.className && (el.className.includes('task') || el.className.includes('crow') || el.className.includes('trow') || el.className.includes('card')) && el.innerText && el.innerText.includes('Ikuti di Instagram');
});
return items.map(el => ({
    tag: el.tagName,
    className: el.className,
    text: el.innerText.trim(),
    attributes: Array.from(el.attributes).map(a => `${a.name}="${a.value}"`).join(' '),
    outerHTML: el.outerHTML
}));
""")

print(f"Found {len(tasks_data)} matching task items in column 2")
with open("d:/automation1/tasks_column2.json", "w", encoding="utf-8") as f:
    json.dump(tasks_data, f, indent=2)

# Let's find the exact clickable row for the first Instagram task
first_task = driver.find_elements(By.XPATH, "//button[contains(., 'Ikuti di Instagram')] | //div[contains(@class, 'row') and contains(., 'Ikuti di Instagram')] | //div[@role='button' and contains(., 'Ikuti di Instagram')]")
if not first_task:
    # Let's inspect all children of the middle column
    first_task = driver.find_elements(By.XPATH, "//*[contains(text(), 'Ikuti di Instagram')]/ancestor::button[1] | //*[contains(text(), 'Ikuti di Instagram')]/ancestor::div[contains(@class, 'row') or contains(@class, 'card')][1]")

print(f"Candidate task rows found: {len(first_task)}")
if first_task:
    print("Clicking first candidate task...")
    first_task[0].click()
    time.sleep(2)

# Step 3: Inspect Right Column Detail Panel (Mulai button, Buka profil, etc.)
panel_data = driver.execute_script("""
const res = {};
// Search for buttons or cards in the right column
const rightCol = Array.from(document.querySelectorAll('button, a, div[role="button"], .card, div')).filter(el => {
    const t = el.innerText ? el.innerText.trim() : '';
    return t.startsWith('Mulai') || t.includes('Buka profil') || t.includes('Konfirmasi') || t.includes('Periksa') || t.includes('BAYARAN');
});
res.elements = rightCol.map(el => ({
    tag: el.tagName,
    className: el.className,
    text: el.innerText.trim(),
    attributes: Array.from(el.attributes).map(a => `${a.name}="${a.value}"`).join(' '),
    outerHTML: el.outerHTML
}));
return res;
""")

with open("d:/automation1/panel_column3.json", "w", encoding="utf-8") as f:
    json.dump(panel_data, f, indent=2)

print("Saved panel_column3.json successfully!")
