def calculate_x(a, b):
    if a < b:
        return b / a + 1
    elif a == b:
        return 25
    else:
        return (a ** 3 - 5) / b


def print_pyramid(n):
    print(" " * n + "1")
    for i in range(1, n + 1):
        print(" " * (n - i) + " ".join([str(i)] * (i + 1)))
    for i in range(n - 1, 0, -1):
        print(" " * (n - i) + " ".join([str(i)] * (i + 1)))
    print(" " * n + "1")


a = int(input("Введіть a (від 1 до 100): "))
while a < 1 or a > 100:
    a = int(input("Помилка! Введіть a від 1 до 100: "))

b = int(input("Введіть b (від 1 до 100): "))
while b < 1 or b > 100:
    b = int(input("Помилка! Введіть b від 1 до 100: "))

print("Значення X =", calculate_x(a, b))

n = int(input("\nВведіть N для піраміди (від 1 до 10): "))
while n < 1 or n > 10:
    n = int(input("Помилка! Введіть N від 1 до 10: "))

print_pyramid(n)