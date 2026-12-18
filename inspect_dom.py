from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import time
import json

options = Options()
options.add_experimental_option("debuggerAddress", "127.0.0.1:9222")

driver = webdriver.Chrome(options=options)

print(f"Total window handles: {len(driver.window_handles)}")
target_handle = None
for h in driver.window_handles:
    driver.switch_to.window(h)
    print(f"Window: {h} | Title: '{driver.title}' | URL: {driver.current_url}")
    if "pr.social" in driver.current_url or "PR.SOCIAL" in driver.title:
        target_handle = h

if target_handle:
    driver.switch_to.window(target_handle)
    print(f"\n[OK] Switched to target window: {driver.title} ({driver.current_url})")
else:
    print("\n[NOTE] pr.social tab not found among handles, navigating current window to https://pr.social/tasks ...")
    driver.get("https://pr.social/tasks")
    time.sleep(3)

# Save live page source
with open("d:/automation1/live_tasks_dom.html", "w", encoding="utf-8") as f:
    f.write(driver.page_source)
print("Saved live HTML to d:/automation1/live_tasks_dom.html")

# JS detailed analysis
js_dump = """
const res = {};

// 1. Sidebar items
res.sidebar = Array.from(document.querySelectorAll('.side a, nav a, .nav a, a[href*="tasks"]')).map(el => ({
    tag: el.tagName,
    className: el.className,
    href: el.getAttribute('href'),
    text: el.innerText.trim(),
    ariaCurrent: el.getAttribute('aria-current'),
    outerHTML: el.outerHTML
}));

// 2. Platform items
// Find the platform list container and items
const platformList = document.querySelector('.platform, [class*="platform"], [class*="tabs"], [class*="platforms"]');
res.platformListClass = platformList ? platformList.className : null;

res.platforms = Array.from(document.querySelectorAll('a, button, div')).filter(el => {
    const t = el.innerText ? el.innerText.trim() : '';
    return (t.startsWith('Instagram') || t.startsWith('Semua') || t.startsWith('GitHub')) && el.children.length > 0 && el.children.length < 5;
}).map(el => ({
    tag: el.tagName,
    className: el.className,
    text: el.innerText.trim(),
    outerHTML: el.outerHTML
}));

// 3. Task cards in column 2
res.taskCards = Array.from(document.querySelectorAll('a, div, [role="button"]')).filter(el => {
    const t = el.innerText ? el.innerText.trim() : '';
    return t.includes('Ikuti di Instagram') && (t.includes('$') || t.includes('tersisa'));
}).map(el => ({
    tag: el.tagName,
    className: el.className,
    text: el.innerText.trim(),
    outerHTML: el.outerHTML
}));

// 4. Right panel detail & action buttons
res.buttons = Array.from(document.querySelectorAll('button, a, [role="button"], div')).filter(el => {
    const t = el.innerText ? el.innerText.trim() : '';
    return t.startsWith('Mulai') || t.includes('Buka profil') || t.includes('Konfirmasi') || t.includes('Periksa');
}).map(el => ({
    tag: el.tagName,
    className: el.className,
    text: el.innerText.trim(),
    outerHTML: el.outerHTML
}));

return JSON.stringify(res, null, 2);
"""

data = driver.execute_script(js_dump)
with open("d:/automation1/dom_analysis.json", "w", encoding="utf-8") as f:
    f.write(data)
print("Saved detailed DOM analysis to d:/automation1/dom_analysis.json")
