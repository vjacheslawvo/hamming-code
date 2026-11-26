# Виконав: Войцещук Вячеслав РЕ-61мп
# Лабораторна робота з предмету «Захист даних»
# Codewars kata: "Error correction #1 - Hamming Code" (5ef9ca8b76be6d001d5e1c3e)
#
# Суть: завадостійке кодування повторенням (спрощений код Гемінга).
# encode: кожен символ -> 8-бітний ASCII-код, кожен біт повторюємо 3 рази.
# decode: ділимо на трійки, у кожній беремо біт більшості (2 з 3),
#         отримані біти групуємо по 8 і переводимо назад у символи.
# Так виправляється будь-яка одна помилка (bit flip) у кожній трійці.


def encode(string):
    """Кодує текст у рядок з '0'/'1', де кожен біт ASCII потроєний."""
    bits = "".join(f"{ord(ch):08b}" for ch in string)   # 'h' -> "01101000"
    return "".join(bit * 3 for bit in bits)            # '0' -> "000", '1' -> "111"


def decode(bits):
    """Декодує потроєні біти голосуванням більшістю і повертає текст."""
    # 1) кожна трійка -> один біт: якщо одиниць 2 або 3, то біт = 1
    data = "".join(
        "1" if bits[i:i + 3].count("1") >= 2 else "0"
        for i in range(0, len(bits), 3)
    )
    # 2) кожні 8 бітів -> один символ ASCII
    return "".join(chr(int(data[i:i + 8], 2)) for i in range(0, len(data), 8))


if __name__ == "__main__":
    import random

    text = "hey"
    coded = encode(text)
    print(f"encode({text!r}) = {coded}")
    print(f"decode(...)     = {decode(coded)!r}")

    # Імітуємо завади: у кожній трійці інвертуємо один випадковий біт
    noisy = list(coded)
    for i in range(0, len(noisy), 3):
        j = i + random.randrange(3)
        noisy[j] = "1" if noisy[j] == "0" else "0"
    noisy = "".join(noisy)
    print(f"З помилками     = {noisy}")
    print(f"Після decode    = {decode(noisy)!r}")
