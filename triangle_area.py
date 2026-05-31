import math
import sys

def calculate_area(a, b, c):
    if a + b <= c or a + c <= b or b + c <= a:
        return None
    p = (a + b + c) / 2
    area = math.sqrt(p * (p - a) * (p - b) * (p - c))
    return area

def main():
    print("=" * 50)
    print("   Вычисление площади треугольника")
    print("   по формуле Герона")
    print("=" * 50)
    
    try:
        print("\nВведите длины сторон треугольника:")
        a = float(input("Сторона a: "))
        b = float(input("Сторона b: "))
        c = float(input("Сторона c: "))
        
        if a <= 0 or b <= 0 or c <= 0:
            print("\nОшибка: Длины сторон должны быть положительными числами!")
            return
        
        area = calculate_area(a, b, c)
        
        if area is None:
            print("\nОшибка: Треугольника с такими сторонами не существует!")
        else:
            p = (a + b + c) / 2
            print("\n" + "=" * 50)
            print("Результат вычислений:")
            print(f"Сторона a: {a}")
            print(f"Сторона b: {b}")
            print(f"Сторона c: {c}")
            print(f"Полупериметр: {p:.2f}")
            print(f"Площадь треугольника: {area:.3f} кв. ед.")
            print("=" * 50)
            
    except ValueError:
        print("\nОшибка: Введите корректные числа!")

if __name__ == "__main__":
    main()
    input("\nНажмите Enter для выхода...")
