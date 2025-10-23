# Author = Komlev Maxim Vladimirovich
# Group = P3111
# Date = 23.10.2025

import re

def check(text):
    Shablon = re.compile(r'[аеёиоуыэюя]', re.IGNORECASE)
    parts = [part.strip() for part in text.split('/')]
    if len(parts) != 3:
        return "Не хайку. Должно быть 3 строки."
    count = [len(Shablon.findall(part)) for part in parts]
    if count == [5, 7, 5]:
        return "Хайку!"
    else:
        return "Не хайку."
tests = [
    "Вечер за окном. / Еще один день прожит. / Жизнь скоротечна...",
    "Просто текст",
    "Как вишня расцвела! / Она с коня согнала / И князя-гордеца.",
    "Листья падают / гордо с дубу ясени / ничего себе",
    "Папа заходит / в офис / друзья все в шоке"
]
for test in tests:
    print("Тест:", (test))
    print("Результат:", (check(test)))

    print()
