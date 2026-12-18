import os
import sys


def get_value(item, key):
    if isinstance(item, dict):
        return item.get(key)
    return getattr(item, key, None)


def field(items, *args):
    assert len(args) > 0
    for item in items:
        if len(args) == 1:
            value = get_value(item, args[0])
            if value is not None:
                yield value
        else:
            result = {key: get_value(item, key) for key in args if get_value(item, key) is not None}
            if result:
                yield result


if __name__ == '__main__':
    sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lab2'))
    from lab_python_oop.arcsin import ArcSin
    from lab_python_oop.arccos import ArcCos

    arcsin = ArcSin(11)
    arccos = ArcCos(11)
    functions = [arcsin, arccos, arcsin.derivative(), arccos.derivative(), arcsin.derivative().derivative()]

    print('Объекты классов из ЛР2:')
    for function in functions:
        print(function)
    print()
    print("field(functions, 'NAME'):")
    for value in field(functions, 'NAME'):
        print(value)
    print()
    print("field(functions, 'order'):")
    for value in field(functions, 'order'):
        print(value)
    print()
    print("field(functions, 'NAME', 'coef'):")
    for value in field(functions, 'NAME', 'coef'):
        print(value)
    print()
    print("field(functions, 'order', 'source'):")
    for value in field(functions, 'order', 'source'):
        print(value)
