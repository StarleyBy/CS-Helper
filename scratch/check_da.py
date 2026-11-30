import re

with open('books_ru/cheatsheets/atls.html', 'r', encoding='utf-8') as f:
    text = f.read()

sel_calls = re.findall(r"sel\(this,\s*'([^']+)',\s*'([^']+)'\)", text)
print("sel calls found:", len(sel_calls))
groups = {}
for g, v in sel_calls:
    groups.setdefault(g, []).append(v)

for g, vals in groups.items():
    print(f"{g}: {vals}")
