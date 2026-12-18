print("hey brotha, that's real caesar cipher program for encoding and decoding, gotcha?")

key = int(input("Gimme шаг сдвига (key): "))

direction = input("ВЫБЕРИТЕ ЦЕЛЬ: (1) Шифровать или (2) Дешифровать. Напишите 1 или 2: ")

while direction not in ["1", "2"]:
    direction = input("Напишите '1' или '2' в соответствии с вашим выбором: ")

text = input("Введите текст: ")

en_upper = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
en_lower = "abcdefghijklmnopqrstuvwxyz"
ru_upper = "АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ"
ru_lower = "абвгдеёжзийклмнопрстуфхцчшщъыьэюя"


def caesar_cipher(text, key, direction):
    result = ""

    if direction == "2":
        key = -key

    for char in text:
        if char in en_upper:
            alphabet = en_upper
        elif char in en_lower:
            alphabet = en_lower
        elif char in ru_upper:
            alphabet = ru_upper
        elif char in ru_lower:
            alphabet = ru_lower
        else:
            result += char
            continue

        old_index = alphabet.index(char)
        new_index = (old_index + key) % len(alphabet)
        result += alphabet[new_index]

    return result


new_text = caesar_cipher(text, key, direction)

print("Результат:")
print(new_text)