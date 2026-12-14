import math

from lab_python_oop.function import Function


class ArcDerivative(Function):

    def __init__(self, coef, order, source):
        super().__init__(coef)
        self.order = order
        self.source = source

    @property
    def order(self):
        return self.__order

    @order.setter
    def order(self, value):
        if not isinstance(value, int):
            raise TypeError("Порядок производной должен быть целым числом")
        if value < 1:
            raise ValueError("Порядок производной должен быть не меньше 1")
        self.__order = value

    @property
    def source(self):
        return self.__source

    @source.setter
    def source(self, value):
        if not isinstance(value, str) or value == "":
            raise ValueError("Исходная функция должна быть задана непустой строкой")
        self.__source = value

    def in_domain(self, x):
        return -1 < x < 1

    def domain(self):
        return "(-1; 1)"

    def value(self, x):
        self.check(x)
        prev = 1 / math.sqrt(1 - x * x)
        cur = x / (1 - x * x) ** 1.5
        if self.order == 1:
            return self.coef * prev
        for m in range(1, self.order - 1):
            prev, cur = cur, ((2 * m + 1) * x * cur + m * m * prev) / (1 - x * x)
        return self.coef * cur

    def derivative(self):
        return ArcDerivative(self.coef, self.order + 1, self.source)

    def __str__(self):
        return "({}){}".format(self.source, "'" * self.order)
