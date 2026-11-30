with open('books_ru/cheatsheets/hepatology.html', 'r', encoding='utf-8') as f:
    text = f.read()

# Check key elements and concepts required by user
checks = [
    "ишемический гепатит",
    "шоковая печень",
    "застойная гепатопатия",
    "кардиальный цирроз",
    "правожелудочковой недостаточности",
    "механическая желтуха",
    "синдром билирубинемии после ИК",
    "гемолиз",
    "Child-Pugh",
    "MELD",
    "MELD-Na",
    "MELD 3.0",
    "King's College",
    "Королевского колледжа",
    "спиронолактон + фуросемид",
    "100 мг : 40 мг",
    "8 г",
    "альбумин 20%",
    "спонтанный бактериальный перитонит",
    "лапароцентез",
    "250 в 1 мкл",
    "цефотаксим",
    "цефтриаксон",
    "West Haven",
    "лактулоза",
    "рифаксимин",
    "L-орнитин L-аспартат",
    "L-LOLA",
    "Гепа-Мерц",
    "гепаторенальный синдром",
    "ГРС-ОПП",
    "ICA",
    "терлипрессин",
    "норадреналин",
    "перебалансированный гемостаз",
    "СЗП",
    "ROTEM",
    "ТЭГ"
]

all_found = True
for c in checks:
    if c.lower() in text.lower():
        print(f"FOUND: {c}")
    else:
        print(f"MISSING: {c}")
        all_found = False

print("All clinical concepts found:", all_found)
