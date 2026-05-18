# task2.py
# Программа для подсчета чисел в диапазоне [60, 75], а также нахождения минимума и максимума среди них

def get_positive_integer(prompt):
    """Запрашивает у пользователя положительное целое число с обработкой ошибок"""
    while True:
        try:
            value = int(input(prompt))
            if value <= 0:
                print("❌ Ошибка: количество чисел должно быть положительным. Попробуйте снова.")
                continue
            return value
        except ValueError:
            print("❌ Ошибка: введите целое число.")

def main():
    print("=" * 50)
    print("📊 Программа анализа чисел в диапазоне [60, 75]")
    print("=" * 50)

    # Шаг 1: запрос количества чисел
    N = get_positive_integer("➡️ Введите количество чисел N: ")

    # Инициализация переменных
    count_in_range = 0
    min_in_range = None
    max_in_range = None

    # Шаг 2: цикл ввода и обработки
    for i in range(1, N + 1):
        print(f"\n🔢 Ввод числа #{i}:")
        while True:
            try:
                num = float(input("   Число: "))
                break
            except ValueError:
                print("   ❌ Ошибка: введите число (целое или дробное).")

        # Проверка диапазона [60, 75]
        if 60 <= num <= 75:
            count_in_range += 1
            if min_in_range is None or num < min_in_range:
                min_in_range = num
            if max_in_range is None or num > max_in_range:
                max_in_range = num

    # Шаг 3: вывод результатов
    print("\n" + "=" * 50)
    print("📈 РЕЗУЛЬТАТЫ:")
    print("=" * 50)
    print(f"✅ Всего введено чисел: {N}")
    print(f"🎯 Чисел в диапазоне [60, 75]: {count_in_range}")

    if count_in_range > 0:
        print(f"📉 Минимальное число в диапазоне: {min_in_range}")
        print(f"📈 Максимальное число в диапазоне: {max_in_range}")
    else:
        print("⚠️ Внимание: ни одно число не попало в диапазон [60, 75].")

    print("\n🏁 Программа завершена.")

if __name__ == "__main__":
    main()