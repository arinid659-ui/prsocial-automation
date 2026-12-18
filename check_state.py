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

# Ambil dialog / modal / toast / pesan error
state = driver.execute_script("""
const toast = document.querySelector('.toast, #toast, .ov, [role="dialog"], [role="alertdialog"], .act');
return {
    toastText: toast ? toast.innerText : null,
    toastHTML: toast ? toast.outerHTML : null,
    activeTaskBanner: document.querySelector('[data-go="resume"]') ? document.querySelector('[data-go="resume"]').outerHTML : null
};
""")

print("Current UI State:")
print(json.dumps(state, indent=2))
