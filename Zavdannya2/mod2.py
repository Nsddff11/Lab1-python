import math


def print_sqrt_table():
    print(f"{'Число':<8}{'Корінь':<10}")
    print("-" * 18)
    for i in range(100, 0, -1):
        print(f"{i:<8}{math.sqrt(i):<10.4f}")