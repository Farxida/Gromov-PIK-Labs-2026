from tabulate import tabulate

from lab_python_oop.arcsin import ArcSin
from lab_python_oop.arccos import ArcCos

N = 11
POINTS = [-1, -0.5, 0, 0.5, 1]

MENU = """
Выберите тип объекта для демонстрации:
1 — арксинус (ArcSin)
2 — арккосинус (ArcCos)
3 — производная (ArcDerivative)
4 — все объекты (полиморфизм)
0 — выход"""


def print_table(functions):
    rows = []
    for x in POINTS:
        row = [x]
        for f in functions:
            if f.in_domain(x):
                v = round(f.value(x), 4)
                if v == 0:
                    v = 0.0
                row.append(v)
            else:
                row.append("не опр.")
        rows.append(row)
    print(tabulate(rows, headers=["x"] + [str(f) for f in functions]))


def try_set(obj, name, bad_value):
    try:
        setattr(obj, name, bad_value)
    except (TypeError, ValueError) as e:
        print("{} = {!r} -> ошибка: {}".format(name, bad_value, e))


def demo_function(f):
    print(f)
    print("Коэффициент k =", f.coef)
    print("Область определения:", f.domain())
    print("f(0.5) =", round(f.value(0.5), 4))
    d1 = f.derivative()
    d2 = d1.derivative()
    print("Первая производная:", d1)
    print("Вторая производная:", d2)
    print_table([f, d1, d2])
    try:
        f.value(2)
    except ValueError as e:
        print("f(2) -> ошибка:", e)
    try_set(f, "coef", 0)
    try_set(f, "coef", "abc")
    f.coef = 2
    print("После f.coef = 2:", f, "->", "f(0.5) =", round(f.value(0.5), 4))


def demo_arcsin():
    f = ArcSin(N)
    demo_function(f)
    print("Перегрузка: arcsin(0.5) в градусах =", round(ArcSin().value(0.5, degrees=True), 4))


def demo_arccos():
    demo_function(ArcCos(N))


def demo_derivative():
    d = ArcSin(N).derivative()
    print(d)
    print("Порядок n =", d.order, "| исходная функция:", d.source, "| коэффициент k =", d.coef)
    print("Область определения:", d.domain(), "(у арксинуса:", ArcSin(N).domain() + ")")
    print("x = 1 входит в область определения?", d.in_domain(1))
    d2 = d.derivative()
    d3 = d2.derivative()
    print("Производные следующих порядков:", d2, "и", d3, "| порядок", d3.order)
    print_table([d, d2, d3])
    try:
        d.value(1)
    except ValueError as e:
        print("value(1) -> ошибка:", e)
    try_set(d, "order", 0)
    try_set(d, "order", 1.5)
    try_set(d, "source", "")


def demo_all():
    functions = [ArcSin(N), ArcCos(N), ArcSin(N).derivative(), ArcCos(N).derivative()]
    for f in functions:
        print("{:<20} тип: {:<14} f(0.5) = {}".format(str(f), type(f).__name__, round(f.value(0.5), 4)))
    print_table(functions)


def main():
    while True:
        print(MENU)
        choice = input("Ваш выбор: ")
        if choice == "1":
            demo_arcsin()
        elif choice == "2":
            demo_arccos()
        elif choice == "3":
            demo_derivative()
        elif choice == "4":
            demo_all()
        elif choice == "0":
            break
        else:
            print("Нет такого пункта, повторите выбор")


if __name__ == "__main__":
    main()
