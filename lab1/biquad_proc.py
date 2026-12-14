import sys
import math


def get_coef(index, prompt):
    if index < len(sys.argv):
        try:
            return float(sys.argv[index])
        except ValueError:
            print('Параметр "{}" некорректен и проигнорирован.'.format(sys.argv[index]))
    while True:
        print(prompt)
        s = input()
        try:
            return float(s)
        except ValueError:
            print('Значение "{}" не является числом. Повторите ввод.'.format(s))


def get_discriminant(a, b, c):
    return b * b - 4 * a * c


def get_roots(a, b, c):
    t_values = []
    d = get_discriminant(a, b, c)
    if d == 0:
        t_values.append(-b / (2 * a))
    elif d > 0:
        t_values.append((-b + math.sqrt(d)) / (2 * a))
        t_values.append((-b - math.sqrt(d)) / (2 * a))
    roots = []
    for t in t_values:
        if t > 0:
            roots.append(-math.sqrt(t))
            roots.append(math.sqrt(t))
        elif t == 0:
            roots.append(0.0)
    roots.sort()
    return roots


def main():
    a = get_coef(1, 'Введите коэффициент A:')
    b = get_coef(2, 'Введите коэффициент B:')
    c = get_coef(3, 'Введите коэффициент C:')
    if a == 0:
        print('Коэффициент A не должен быть равен нулю.')
        return
    print('Уравнение: {}*x^4 + {}*x^2 + {} = 0'.format(a, b, c))
    print('Дискриминант: {}'.format(get_discriminant(a, b, c)))
    roots = get_roots(a, b, c)
    if len(roots) == 0:
        print('Действительных корней нет.')
    else:
        print('Количество действительных корней: {}'.format(len(roots)))
        for i in range(len(roots)):
            print('x{} = {}'.format(i + 1, roots[i]))


if __name__ == '__main__':
    main()
