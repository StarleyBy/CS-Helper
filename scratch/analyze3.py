import re

with open('books/cheatsheets/steroids.html', 'r', encoding='utf-8') as f:
    text = f.read()

sections = re.findall(r'<section\s+class="tab[^"]*"\s+id="([^"]+)">', text)
print("Sections found:", sections)

# Print headings in each section
for s_id in sections:
    # find section content
    pattern = rf'<section\s+class="tab[^"]*"\s+id="{s_id}">(.*?)(?=</section>)'
    m = re.search(pattern, text, re.DOTALL)
    if m:
        s_text = m.group(1)
        h2s = re.findall(r'<h[234][^>]*>(.*?)</h[234]>', s_text)
        print(f"\n--- Section {s_id} (length {len(s_text)}) ---")
        for h in h2s[:10]:
            clean = re.sub(r'<[^>]+>', '', h).strip()
            print("  ", clean)
