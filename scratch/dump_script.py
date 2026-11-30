with open('books/cheatsheets/steroids.html', 'r', encoding='utf-8') as f:
    text = f.read()

import re

m = re.search(r'<script>(.*?)</script>', text, re.DOTALL)
if m:
    with open('scratch/script.js', 'w', encoding='utf-8') as out:
        out.write(m.group(1))
    print("Script dumped, length:", len(m.group(1)))
