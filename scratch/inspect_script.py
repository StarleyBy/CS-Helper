with open('books/cheatsheets/steroids.html', 'r', encoding='utf-8') as f:
    text = f.read()

script_start = text.find('<script>')
script_end = text.find('</script>')
script = text[script_start+8:script_end]

lines = script.splitlines()
print(f"Script total lines: {len(lines)}")

# Let's inspect variable definitions at the beginning of script
for i in range(min(120, len(lines))):
    print(lines[i])
