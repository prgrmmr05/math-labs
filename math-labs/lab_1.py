import math

EPSILON1 = 0.001
DELTA1 = 0.01
EPSILON2 = 0.0001
DELTA2 = 0.001

MPI_X0 = 2.5
MPI_C = 0.3

NEWTON_X0 = 2.5
MMN_X0 = 2.5


def f(x):
    return 2 * math.sin(x) - x + 0.4

def df(x):
    return 2 * math.cos(x) - 1


def print_header(method_name, epsilon, delta):
    print(f"\n{method_name}")
    print(f"ε = {epsilon}, δ = {delta}")
    print("-----------------------------------------------------------------------------------------------------------------")
    print(f"{'n':<5}{'x_n':<15}{'x_n+1':<15}{'f(x_n+1)':<15}{'|x_n+1 - x_n|':<15}{'|x_n+1 - x_n| < ε':<20}{'|f(x_n+1)| < δ':<20}")
    print("-----------------------------------------------------------------------------------------------------------------")

def print_row(n, x_n, x_next, fx_next, epsilon, delta):
    diff_x = abs(x_next - x_n)
    cond1 = diff_x < epsilon
    cond2 = abs(fx_next) < delta
    print(f"{n:<5}{x_n:<15.10f}{x_next:<15.10f}{fx_next:<15.10f}{diff_x:<15.10f}{str(cond1):<20}{str(cond2):<20}")


def simple_iteration(x0, epsilon, delta):
    print_header("Метод простых итераций", epsilon, delta)
    x_n = x0
    n = 0

    x_next = x_n + MPI_C * f(x_n)
    fx_next = f(x_next)
    print_row(n, x_n, x_next, fx_next, epsilon, delta)

    while abs(x_next - x_n) >= epsilon or abs(fx_next) >= delta:
        x_n = x_next
        n += 1
        x_next = x_n + MPI_C * f(x_n)
        fx_next = f(x_next)
        print_row(n, x_n, x_next, fx_next, epsilon, delta)

    print("-----------------------------------------------------------------------------------------------------------------")
    print(f"Найденный корень: {x_next:.10f}")
    print("-----------------------------------------------------------------------------------------------------------------")


def newton_method(x0, epsilon, delta):
    print_header("Метод Ньютона", epsilon, delta)
    x_n = x0
    n = 0

    x_next = x_n - f(x_n) / df(x_n)
    fx_next = f(x_next)
    print_row(n, x_n, x_next, fx_next, epsilon, delta)

    while abs(x_next - x_n) >= epsilon or abs(fx_next) >= delta:
        x_n = x_next
        n += 1
        x_next = x_n - f(x_n) / df(x_n)
        fx_next = f(x_next)
        print_row(n, x_n, x_next, fx_next, epsilon, delta)

    print("-----------------------------------------------------------------------------------------------------------------")
    print(f"Найденный корень: {x_next:.10f}")
    print("-----------------------------------------------------------------------------------------------------------------")


def modified_newton(x0, epsilon, delta):
    print_header("Модифицированный метод Ньютона", epsilon, delta)
    x_n = x0
    n = 0
    df_const = df(x0)

    x_next = x_n - f(x_n) / df_const
    fx_next = f(x_next)
    print_row(n, x_n, x_next, fx_next, epsilon, delta)

    while abs(x_next - x_n) >= epsilon or abs(fx_next) >= delta:
        x_n = x_next
        n += 1
        x_next = x_n - f(x_n) / df_const
        fx_next = f(x_next)
        print_row(n, x_n, x_next, fx_next, epsilon, delta)

    print("-----------------------------------------------------------------------------------------------------------------")
    print(f"Найденный корень: {x_next:.10f}")
    print("-----------------------------------------------------------------------------------------------------------------")


simple_iteration(MPI_X0, EPSILON1, DELTA1)
newton_method(NEWTON_X0, EPSILON1, DELTA1)
modified_newton(MMN_X0, EPSILON1, DELTA1)

simple_iteration(MPI_X0, EPSILON2, DELTA2)
newton_method(NEWTON_X0, EPSILON2, DELTA2)
modified_newton(MMN_X0, EPSILON2, DELTA2)