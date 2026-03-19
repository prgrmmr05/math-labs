eps = 0.001
initial_x, initial_y = 1.0, 0.0
rr = 10000


def show_table_header():
    print("-" * 135)
    print(
        f"| {'k':<3} | {'X(k)':<8} | {'X(k+1)':<8} | {'|X(k+1)-X(k)|':<13} | {'Y(k)':<8} | {'Y(k+1)':<8} | {'|Y(k+1)-Y(k)|':<13} | {'|X(k+1)-X(k)|<=ε':<17} | {'|Y(k+1)-Y(k)|<=ε':<17} |")
    print("-" * 135)


def print_row(k, x0, x1, modx, y0, y1, mody):
    rx0, rx1 = round(x0 * rr) / rr, round(x1 * rr) / rr
    ry0, ry1 = round(y0 * rr) / rr, round(y1 * rr) / rr
    rmodx, rmody = round(modx * rr) / rr, round(mody * rr) / rr

    cond_x = modx <= eps
    cond_y = mody <= eps

    print(
        f"| {k:<3} | {rx0:<8.4f} | {rx1:<8.4f} | {rmodx:<13.4f} | {ry0:<8.4f} | {ry1:<8.4f} | {rmody:<13.4f} | {str(cond_x):<17} | {str(cond_y):<17} |")


def method_simple_iterations():
    k = 0
    x1, y1 = initial_x, initial_y
    modx, mody = eps + 1.0, eps + 1.0

    while (modx > eps) or (mody > eps):
        x0, y0 = x1, y1

        x1 = (x0 ** 2 - (y0 ** 2) + 5 - 2 * y0) / (2 * x0 - 2 * y0)
        y1 = (-(y0 ** 2) + x0 ** 2 + 5 - 2 * x0) / (2 * x0 - 2 * y0)

        modx = abs(x1 - x0)
        mody = abs(y1 - y0)

        print_row(k, x0, x1, modx, y0, y1, mody)
        k += 1

    print(f"\n  Результат МПИ: x = {round(x1*rr)/rr:.4f}, y = {round(y1*rr)/rr:.4f}")
    print(f"  Количество итераций: {k}")


def method_newton():
    k = 0
    x1, y1 = initial_x, initial_y
    modx, mody = eps + 1.0, eps + 1.0

    while (modx > eps) or (mody > eps):
        x0, y0 = x1, y1

        det = 2 * (y0 - x0)

        x1 = x0 + ((x0 - y0) ** 2 + 2 * y0 - 5) / det
        y1 = y0 + (-(x0 - y0) ** 2 + 2 * x0 - 5) / det

        modx = abs(x1 - x0)
        mody = abs(y1 - y0)

        print_row(k, x0, x1, modx, y0, y1, mody)
        k += 1

    print(f"\n  Результат Метода Ньютона: x = {round(x1*rr)/rr:.4f}, y = {round(y1*rr)/rr:.4f}")
    print(f"  Количество итераций: {k}")


def main():
    print("Система нелинейных уравнений:")
    print("x^2 - y^2 - 5 = 0")
    print("x - y - 1 = 0")
    print(f"Начальное приближение: ({initial_x}, {initial_y})")
    print(f"Точность: ε = {eps}\n")

    running = True
    while running:
        print("Команда 1 - поиск корней по МПИ")
        print("Команда 2 - поиск корней по Методу Ньютона")
        print("Команда 0 - выход")

        cmd = input("Введите команду: ")

        if cmd == '1':
            print("\nМетод простых итераций")
            show_table_header()
            method_simple_iterations()
            print("\nГотово!\n")
        elif cmd == '2':
            print("\nМетод Ньютона")
            show_table_header()
            method_newton()
            print("\nГотово!\n")
        elif cmd == '0':
            running = False
        else:
            print("Ошибка ввода!\n")


if __name__ == "__main__":
    main()