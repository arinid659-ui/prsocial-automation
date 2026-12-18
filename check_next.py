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

next_buttons = driver.execute_script("""
const btns = Array.from(document.querySelectorAll('aside.card.s-task button, aside.card.s-task a, .s-task button, .s-task a'));
return btns.map(el => ({
    tag: el.tagName,
    className: el.className,
    text: el.innerText.trim(),
    dataGo: el.getAttribute('data-go'),
    outerHTML: el.outerHTML
}));
""")

print("Buttons after review:")
print(json.dumps(next_buttons, indent=2))
