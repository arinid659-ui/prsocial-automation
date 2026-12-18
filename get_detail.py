from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import json

options = Options()
options.add_experimental_option("debuggerAddress", "127.0.0.1:9222")

driver = webdriver.Chrome(options=options)
for h in driver.window_handles:
    driver.switch_to.window(h)
    if "pr.social" in driver.current_url:
        break

panel_html = driver.execute_script("""
// Find the rightmost column or card that has task detail
const detailSection = document.querySelector('section.s-task, .s-task, [class*="s-view"], [class*="detail"]');
if (detailSection) return detailSection.outerHTML;

// Or search by header containing BAYARAN
const allSections = Array.from(document.querySelectorAll('section, aside, div.card')).filter(el => {
    return el.innerText && el.innerText.includes('BAYARAN') && el.innerText.includes('SISA SLOT');
});
if (allSections.length > 0) return allSections[0].outerHTML;
return document.body.innerHTML;
""")

with open("d:/automation1/panel_detail.html", "w", encoding="utf-8") as f:
    f.write(panel_html[:20000])

print("Saved panel_detail.html length:", len(panel_html))
