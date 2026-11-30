import re

with open('books/cheatsheets/steroids.html', 'r', encoding='utf-8') as f:
    text = f.read()

# Let's see the tab buttons in html
tab_nav = text[text.find('<div class="tab-grid-wrap">'):text.find('<div class="page">')]
print("Tab navigation section:")
print(tab_nav)

# Let's find tab divs
tabs = re.findall(r'<div id="([^"]+)"[^>]*class="[^"]*tab[^"]*"', text)
print("\nTabs found with broader regex:")
print(tabs)

# Let's find all id attributes on divs with class containing tab
for m in re.finditer(r'<div\s+id="([^"]+)"\s+class="([^"]+)"', text):
    if 'tab' in m.group(2):
        print(f"ID: {m.group(1)}, Class: {m.group(2)}")
