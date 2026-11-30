with open('books/cheatsheets/steroids.html', 'r', encoding='utf-8') as f:
    text = f.read()

import re

for tid in ['t0', 't1', 't2', 't3', 't4']:
    match = re.search(rf'<section class="tab[^"]*" id="{tid}">(.*?)</section>', text, re.DOTALL)
    if match:
        content = match.group(1)
        print(f"=== {tid} === length: {len(content)}")
        with open(f'scratch/{tid}.html', 'w', encoding='utf-8') as out:
            out.write(content)
print("Dumped all tabs to scratch/*.html")
