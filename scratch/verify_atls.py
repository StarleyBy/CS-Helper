import re

with open('books_ru/cheatsheets/atls.html', 'r', encoding='utf-8') as f:
    text = f.read()

ids_in_js = set(re.findall(r"document\.getElementById\(['\"](.*?)['\"]\)", text))
ids_in_html = set(re.findall(r"id=['\"](.*?)['\"]", text))

missing = ids_in_js - ids_in_html
print('IDs in JS:', len(ids_in_js))
print('IDs in HTML:', len(ids_in_html))
print('Missing IDs:', missing)

onclicks = set(re.findall(r"onclick=['\"](.*?)['\"]", text))
print('Total unique onclicks:', len(onclicks))
for o in sorted(onclicks):
    print('  ', o)
