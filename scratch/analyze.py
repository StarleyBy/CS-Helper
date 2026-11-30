import re

with open('books/cheatsheets/steroids.html', 'r', encoding='utf-8') as f:
    text = f.read()

print('File length in characters:', len(text))
# Find tab navigation
tab_matches = re.findall(r'<button class="tg[^"]*" onclick="showTab\(\'([^\']+)\'[^"]*">(.*?)</button>', text, re.DOTALL)
print("Tab navigation buttons:")
for t_id, content in tab_matches:
    clean_content = re.sub(r'\s+', ' ', content).strip()
    print(f"  Tab: {t_id} -> {clean_content}")

# Find all tab div IDs
tab_divs = re.findall(r'<div id="([^"]+)" class="tab([^"]*)"', text)
print("\nTab div IDs:")
for t_id, cls in tab_divs:
    print(f"  {t_id} (class='tab{cls}')")

# Find sections/headings
headings = re.findall(r'<(h[1-4]|div class="sec-hdr"|div class="card-title")[^>]*>(.*?)</\1>', text, re.DOTALL)
print(f"\nHeadings count: {len(headings)}")
for tag, h in headings[:25]:
    clean_h = re.sub(r'<[^>]+>', '', h).strip()
    print(f"  [{tag}] {clean_h}")

# Check script part
script_match = re.search(r'<script>(.*?)</script>', text, re.DOTALL)
if script_match:
    script_text = script_match.group(1)
    print(f"\nScript found! Total chars: {len(script_text)}, lines: {len(script_text.splitlines())}")
    # find functions defined
    funcs = re.findall(r'function\s+([a-zA-Z0-9_]+)\s*\(', script_text)
    print("Functions:", funcs)
