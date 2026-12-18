from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import time

options = Options()
options.add_experimental_option("debuggerAddress", "127.0.0.1:9222")

driver = webdriver.Chrome(options=options)
for h in driver.window_handles:
    driver.switch_to.window(h)
    if "pr.social" in driver.current_url:
        break

# Set window size to full desktop
driver.set_window_size(1400, 900)
driver.maximize_window()
time.sleep(1)

# Close any bottom sheet or modal if open
try:
    close_btn = driver.find_elements(By.CSS_SELECTOR, 'button[data-more-close], button.xbtn')
    if close_btn:
        close_btn[0].click()
        print("Closed bottom sheet modal.")
        time.sleep(1)
except Exception:
    pass

# Ensure on /tasks
if "/tasks" not in driver.current_url:
    driver.get("https://pr.social/tasks")
    time.sleep(3)

print("Window size:", driver.get_window_size())
print("Page title:", driver.title)
driver.save_screenshot("d:/automation1/desktop_view.png")
print("Saved screenshot to d:/automation1/desktop_view.png")
