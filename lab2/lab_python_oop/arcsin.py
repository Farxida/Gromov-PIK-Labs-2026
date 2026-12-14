import math

from lab_python_oop.function import Function
from lab_python_oop.arc_derivative import ArcDerivative


class ArcSin(Function):

    NAME = "arcsin"

    def __init__(self, coef=1):
        super().__init__(coef)

    def value(self, x, degrees=False):
        self.check(x)
        result = self.coef * math.asin(x)
        if degrees:
            return math.degrees(result)
        return result

    def derivative(self):
        return ArcDerivative(self.coef, 1, str(self))

    def __str__(self):
        return "{}·{}(x)".format(self.coef, self.NAME)
