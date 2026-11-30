with open('books/cheatsheets/steroids.html', 'r', encoding='utf-8') as f:
    text = f.read()

script_start = text.find('<script>')
script_end = text.find('</script>')
script = text[script_start+8:script_end]

lines = script.splitlines()

# print from line 115 to end
for i in range(115, len(lines)):
    print(f"{i}: {lines[i]}")
