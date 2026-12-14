from abc import ABC, abstractmethod


class Function(ABC):

    def __init__(self, coef):
        self.coef = coef

    @property
    def coef(self):
        return self.__coef

    @coef.setter
    def coef(self, value):
        if not isinstance(value, (int, float)):
            raise TypeError("Коэффициент должен быть числом")
        if value == 0:
            raise ValueError("Коэффициент не может быть равен нулю")
        self.__coef = value

    def in_domain(self, x):
        return -1 <= x <= 1

    def domain(self):
        return "[-1; 1]"

    def check(self, x):
        if not isinstance(x, (int, float)):
            raise TypeError("Аргумент должен быть числом")
        if not self.in_domain(x):
            raise ValueError("x = {} не входит в область определения {}".format(x, self.domain()))

    @abstractmethod
    def value(self, x):
        pass

    @abstractmethod
    def derivative(self):
        pass
