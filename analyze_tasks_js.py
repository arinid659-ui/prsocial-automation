import re
with open('d:/automation1/tasks_app.js', 'r', encoding='utf-8') as f:
    text = f.read()

target = "apicheck"
matches = [m.start() for m in re.finditer(re.escape(target), text)]
for idx in matches:
    print("--- APICHECK MATCH ---")
    print(text[max(0, idx-200):idx+300])
