import re

with open('books/cheatsheets/hepatology.html', 'r', encoding='utf-8') as f:
    orig = f.read()

with open('books_ru/cheatsheets/hepatology.html', 'r', encoding='utf-8') as f:
    ru = f.read()

orig_ids = set(re.findall(r'id=["\']([^"\']+)["\']', orig))
ru_ids = set(re.findall(r'id=["\']([^"\']+)["\']', ru))

missing = orig_ids - ru_ids
print('Original IDs count:', len(orig_ids))
print('Russian IDs count:', len(ru_ids))
print('Missing IDs:', missing)
