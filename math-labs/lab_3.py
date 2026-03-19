eps = 0.001

initial_x = 0.6
initial_y = 0.125
initial_z = 0.9

rr = 10000


def show_table_header():
    w = 235
    print("-" * w)
    print(
        f"| {'k':<3} | "
        f"{'X(k)':<8} | {'X(k+1)':<8} | {'|x(k+1)-x(k)|':<15} | "
        f"{'Y(k)':<8} | {'Y(k+1)':<8} | {'|y(k+1)-y(k)|':<15} | "
        f"{'Z(k)':<8} | {'Z(k+1)':<8} | {'|z(k+1)-z(k)|':<15} | "
        f"{'|x(k+1)-x(k)|<=ε':<18} | {'|y(k+1)-y(k)|<=ε':<18} | {'|z(k+1)-z(k)|<=ε':<18} |"
    )
    print("-" * w)


def print_row(k, x0, x1, modx, y0, y1, mody, z0, z1, modz):
    rx0   = round(x0   * rr) / rr
    rx1   = round(x1   * rr) / rr
    ry0   = round(y0   * rr) / rr
    ry1   = round(y1   * rr) / rr
    rz0   = round(z0   * rr) / rr
    rz1   = round(z1   * rr) / rr
    rmodx = round(modx * rr) / rr
    rmody = round(mody * rr) / rr
    rmodz = round(modz * rr) / rr

    cond_x = modx <= eps
    cond_y = mody <= eps
    cond_z = modz <= eps

    print(
        f"| {k:<3} | "
        f"{rx0:<8.4f} | {rx1:<8.4f} | {rmodx:<15.4f} | "
        f"{ry0:<8.4f} | {ry1:<8.4f} | {rmody:<15.4f} | "
        f"{rz0:<8.4f} | {rz1:<8.4f} | {rmodz:<15.4f} | "
        f"{str(cond_x):<18} | {str(cond_y):<18} | {str(cond_z):<18} |"
    )


def method_simple_iterations():
    k = 0
    x1, y1, z1 = initial_x, initial_y, initial_z
    modx = eps + 1.0
    mody = eps + 1.0
    modz = eps + 1.0

    while (modx > eps) or (mody > eps) or (modz > eps):
        x0, y0, z0 = x1, y1, z1

        x1 = (3.0 + y0 + z0) / 5.0
        y1 = (1.0 + 6.0 * x0 + z0) / 8.0
        z1 = (9.0 - 2.0 * x0 + 3.0 * y0) / 10.0

        modx = abs(x1 - x0)
        mody = abs(y1 - y0)
        modz = abs(z1 - z0)

        print_row(k, x0, x1, modx, y0, y1, mody, z0, z1, modz)
        k += 1

    print(f"\n  Результат МПИ: x = {round(x1*rr)/rr:.4f}, "
          f"y = {round(y1*rr)/rr:.4f}, z = {round(z1*rr)/rr:.4f}")
    print(f"  Количество итераций: {k}")


def method_seidel():
    k = 0
    x1, y1, z1 = initial_x, initial_y, initial_z
    modx = eps + 1.0
    mody = eps + 1.0
    modz = eps + 1.0

    while (modx > eps) or (mody > eps) or (modz > eps):
        x0, y0, z0 = x1, y1, z1

        x1 = (3.0 + y0 + z0) / 5.0
        y1 = (1.0 + 6.0 * x1 + z0) / 8.0
        z1 = (9.0 - 2.0 * x1 + 3.0 * y1) / 10.0

        modx = abs(x1 - x0)
        mody = abs(y1 - y0)
        modz = abs(z1 - z0)

        print_row(k, x0, x1, modx, y0, y1, mody, z0, z1, modz)
        k += 1

    print(f"\n  Результат Зейделя: x = {round(x1*rr)/rr:.4f}, "
          f"y = {round(y1*rr)/rr:.4f}, z = {round(z1*rr)/rr:.4f}")
    print(f"  Количество итераций: {k}")


def main():
    print("=" * 50)
    print("  СЛАУ Вариант 4:")
    print("  5x  -  y  -  z  =  3")
    print("  6x  - 8y  +  z  = -1")
    print("  2x  - 3y + 10z  =  9")
    print(f"\n  Точность: ε = {eps}")
    print(f"  Начальное приближение: x0={initial_x}, y0={initial_y}, z0={initial_z}")
    print(f"  Аналитическое решение: x=1, y=1, z=1")
    print("=" * 50)

    running = True
    while running:
        print("\nКоманда 1 - МПИ")
        print("Команда 2 - Метод Зейделя")
        print("Команда 0 - Выход")
        cmd = input("Введите команду: ")

        if cmd == '1':
            print("\nМетод простых итераций")
            show_table_header()
            method_simple_iterations()
            print()
        elif cmd == '2':
            print("\nМетод Зейделя")
            show_table_header()
            method_seidel()
            print()
        elif cmd == '0':
            running = False
        else:
            print("Ошибка ввода!\n")


if __name__ == "__main__":
    main()