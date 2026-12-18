with open('d:/automation1/core.js', 'r', encoding='utf-8') as f:
    text = f.read()

import re
matches = [m.start() for m in re.finditer(r'\.js|\.css|/cab/', text)]
print(f"Total script/css occurrences: {len(matches)}")
for idx in matches:
    print(text[max(0, idx-50):idx+50])
