def check_number(num):
    # Проверяем, является ли число целым
    if isinstance(num, int):
        # Проверяем четность
        if num % 2 == 0:
            return f"{num} - целое и четное число"
        else:
            return f"{num} - целое и нечетное число"
    else:
        return f"{num} - не целое число"

# Примеры использования
try:
    # Ввод числа от пользователя
    user_input = input("Введите число: ")
    number = float(user_input)  # Преобразуем в число
    
    # Проверяем, является ли введенное число целым
    if number.is_integer():
        result = check_number(int(number))
    else:
        result = f"{number} - не целое число"
    
    print(result)

except ValueError:
    print("Ошибка: Введите корректное число")