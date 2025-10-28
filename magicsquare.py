import random

def generate_magic_square_3x3():
    # Базовый магический квадрат 3x3 (с числами 1-9)
    base = [
        [8, 1, 6],
        [3, 5, 7],
        [4, 9, 2]
    ]
    
    # Случайно поворачиваем и/или отражаем
    transformations = [
        lambda m: m,  # без изменений
        lambda m: [row[::-1] for row in m],  # отразить по горизонтали
        lambda m: list(map(list, zip(*m)))[::-1],  # повернуть на 90° по часовой
        lambda m: [row[::-1] for row in list(map(list, zip(*m)))],  # повернуть на 180°
    ]
    
    transformed = random.choice(transformations)(base)
    
    print("Магический квадрат 3×3:")
    for row in transformed:
        print(" ".join(f"{x:2}" for x in row))
    
    magic_sum = sum(transformed[0])
    print(f"\nМагическая сумма: {magic_sum}")

# Запуск
random.seed()  # для настоя