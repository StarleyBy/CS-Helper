import re

with open('books/cheatsheets/steroids.html', 'r', encoding='utf-8') as f:
    text = f.read()

# Let's inspect the head and header
header_part = text[:text.find('<section class="tab active" id="t0">')]
print("=== HEADER PART ===")
print(header_part)
