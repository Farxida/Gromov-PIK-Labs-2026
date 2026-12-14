import math

from lab_python_oop.function import Function
from lab_python_oop.arc_derivative import ArcDerivative


class ArcCos(Function):

    NAME = "arccos"

    def __init__(self, coef=1):
        super().__init__(coef)

    def value(self, x):
        self.check(x)
        return self.coef * math.acos(x)

    def derivative(self):
        return ArcDerivative(-self.coef, 1, str(self))

    def __str__(self):
        return "{}·{}(x)".format(self.coef, self.NAME)
