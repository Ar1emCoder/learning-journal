import random
import string


# url_to_code = {url: code}
# code_to_data = {code: {"url": url, "click": click}}

url_to_code = {}
code_to_data = {}

def shorten(url: str) -> str:
    if url in url_to_code:
        return url_to_code[url]

    while True:
        code = ''.join(random.choices(string.ascii_letters + string.digits, k=6))

        if code not in code_to_data:
            break

    url_to_code[url] = code
    code_to_data[code] = {"url": url, "click": 0}

    return code


def resolve(code: str) -> str:
    if code not in code_to_data:
        raise ValueError("Код не найден")

    code_to_data[code]["click"] += 1

    return code_to_data[code]["url"]


def stats(code: str) -> dict:
    if code not in code_to_data:
        raise ValueError("Код не найден")

    return {"url": code_to_data[code]["url"], "click": code_to_data[code]["click"]}


# ==========================================
# БЛОК РУЧНОГО ТЕСТИРОВАНИЯ
# ==========================================

print("🚀 Запуск тестов URL Shortener...\n")

# 1. Тест базового сокращения и восстановления
url1 = "https://www.google.com"
code1 = shorten(url1)
resolved_url1 = resolve(code1)

print(f"1. Базовый тест:")
print(f"   Оригинальный URL: {url1}")
print(f"   Сгенерированный код: {code1}")
print(f"   Восстановленный URL: {resolved_url1}")
assert resolved_url1 == url1, "Ошибка: восстановленный URL не совпадает с оригиналом!"
print("   ✅ Пройден\n")

# 2. Тест идемпотентности (повторный вызов с тем же URL)
code1_again = shorten(url1)
print(f"2. Тест идемпотентности:")
print(f"   Первый код: {code1}")
print(f"   Второй код: {code1_again}")
assert code1 == code1_again, "Ошибка: для одного и того же URL должны возвращаться одинаковые коды!"
print("   ✅ Пройден\n")

# 3. Тест счётчика кликов
print("3. Тест счётчика кликов:")
initial_clicks = code_to_data[code1]["click"]
print(f"   Кликов до вызова resolve: {initial_clicks}")

resolve(code1) # Первый вызов
resolve(code1) # Второй вызов

current_clicks = code_to_data[code1]["click"]
print(f"   Кликов после двух вызовов resolve: {current_clicks}")
assert current_clicks == initial_clicks + 2, "Ошибка: счётчик кликов не увеличился!"
print("   ✅ Пройден\n")

# 4. Тест обработки несуществующего кода (ValueError)
print("4. Тест обработки ошибки:")
fake_code = "fake_code_123"
try:
    resolve(fake_code)
    print("   ❌ ПРОВАЛ: Ошибка не была выброшена!")
except ValueError as e:
    print(f"   Ожидаемая ошибка перехвачена: {e}")
    print("   ✅ Пройден\n")

# 5. Тест функции stats (если ты её уже написал)
print("5. Тест функции stats:")
try:
    stats_data = stats(code1)
    print(f"   Статистика для кода {code1}: {stats_data}")
    assert stats_data["url"] == url1, "Ошибка в stats: неверный URL"
    assert stats_data["click"] == current_clicks, "Ошибка в stats: неверное число кликов"
    print("   ✅ Пройден\n")
except ValueError as e:
    print(f"   ❌ ПРОВАЛ: Ожидалась статистика, но получена ошибка: {e}")

print("🎉 Все ручные тесты успешно пройдены!")