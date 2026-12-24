import mod1
import mod2


while True:
    print("\nОберіть функцію:")
    print("1 - Обчислити y = sqrt(a + b + c)")
    print("2 - Таблиця квадратних коренів [100..1]")
    print("0 - Вихід")

    choice = input("Ваш вибір: ")

    if choice == "1":
        a = float(input("Введіть a: "))
        b = float(input("Введіть b: "))
        c = float(input("Введіть c: "))
        while a + b + c < 0:
            print("Помилка! Сума під коренем не може бути від'ємною.")
            a = float(input("Введіть a: "))
            b = float(input("Введіть b: "))
            c = float(input("Введіть c: "))
        print("Результат y =", mod1.calculate_y(a, b, c))
    elif choice == "2":
        mod2.print_sqrt_table()
    elif choice == "0":
        print("Роботу завершено.")
        break
    else:
        print("Невірний вибір, спробуйте ще раз.")