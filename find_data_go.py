with open('d:/automation1/live_tasks_dom.html', 'r', encoding='utf-8') as f:
    text = f.read()

import re
scripts = re.findall(r'<script[^>]*src=[\'"]([^\'"]+)[\'"]', text)
print("Scripts loaded in live page:")
for s in scripts:
    print(" -", s)
