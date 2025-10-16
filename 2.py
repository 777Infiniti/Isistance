def check_divisible_by_itself(num):
    # Проверяем, является ли число целым
    if not isinstance(num, int):
        return f"{num} - не целое число"
    # Проверяем, не равно ли число нулю
    if num == 0:
        return "0 не делится на себя (деление на 0 невозможно)"
    # Проверяем деление
    if num % num == 0:
        return f"{num} делится на себя"
    return f"{num} не делится на себя"

# Пример использования
try:
    user_input = input("Введите число: ")
    number = float(user_input)
    
    # Проверяем, целое ли число
    if number.is_integer():
        result = check_divisible_by_itself(int(number))
    else:
        result = f"{number} - не целое число"
    
    print(result)

except ValueError:
    print("Ошибка: Введите корректное число")