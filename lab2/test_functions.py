import math
import unittest

from lab_python_oop.function import Function
from lab_python_oop.arcsin import ArcSin
from lab_python_oop.arccos import ArcCos
from lab_python_oop.arc_derivative import ArcDerivative


class TestFunction(unittest.TestCase):

    def test_abstract(self):
        with self.assertRaises(TypeError):
            Function(1)

    def test_hierarchy(self):
        self.assertTrue(issubclass(ArcSin, Function))
        self.assertTrue(issubclass(ArcCos, Function))
        self.assertTrue(issubclass(ArcDerivative, Function))


class TestArcSin(unittest.TestCase):

    def setUp(self):
        self.f = ArcSin(2)

    def test_value(self):
        self.assertAlmostEqual(self.f.value(0), 0)
        self.assertAlmostEqual(self.f.value(1), math.pi)
        self.assertAlmostEqual(self.f.value(-0.5), -math.pi / 3)

    def test_degrees(self):
        self.assertAlmostEqual(ArcSin().value(0.5, degrees=True), 30)
        self.assertAlmostEqual(ArcSin().value(0.5), math.pi / 6)

    def test_outside(self):
        with self.assertRaises(ValueError):
            self.f.value(2)

    def test_type(self):
        with self.assertRaises(TypeError):
            self.f.value("abc")

    def test_coef_setter(self):
        with self.assertRaises(ValueError):
            self.f.coef = 0
        with self.assertRaises(TypeError):
            self.f.coef = "abc"
        self.f.coef = 3
        self.assertEqual(self.f.coef, 3)

    def test_private(self):
        self.assertFalse(hasattr(self.f, "__coef"))
        self.assertTrue(hasattr(self.f, "_Function__coef"))

    def test_str(self):
        self.assertEqual(str(self.f), "2·arcsin(x)")

    def test_derivative(self):
        d = self.f.derivative()
        self.assertIsInstance(d, ArcDerivative)
        self.assertEqual(d.order, 1)
        self.assertAlmostEqual(d.value(0.5), 2 / math.sqrt(0.75))


class TestArcCos(unittest.TestCase):

    def setUp(self):
        self.f = ArcCos(3)

    def test_value(self):
        self.assertAlmostEqual(self.f.value(1), 0)
        self.assertAlmostEqual(self.f.value(0), 3 * math.pi / 2)
        self.assertAlmostEqual(self.f.value(-1), 3 * math.pi)

    def test_no_overload(self):
        with self.assertRaises(TypeError):
            self.f.value(0.5, degrees=True)

    def test_domain(self):
        self.assertTrue(self.f.in_domain(1))
        self.assertEqual(self.f.domain(), "[-1; 1]")

    def test_derivative(self):
        d = self.f.derivative()
        self.assertEqual(d.coef, -3)
        self.assertAlmostEqual(d.value(0), -3)

    def test_str(self):
        self.assertEqual(str(self.f), "3·arccos(x)")
        self.assertEqual(str(self.f.derivative()), "(3·arccos(x))'")


class TestArcDerivative(unittest.TestCase):

    def setUp(self):
        self.d1 = ArcSin().derivative()
        self.d2 = self.d1.derivative()
        self.d3 = self.d2.derivative()

    def test_orders(self):
        self.assertEqual((self.d1.order, self.d2.order, self.d3.order), (1, 2, 3))

    def test_formulas(self):
        x = 0.5
        self.assertAlmostEqual(self.d1.value(x), 1 / math.sqrt(1 - x * x))
        self.assertAlmostEqual(self.d2.value(x), x / (1 - x * x) ** 1.5)
        self.assertAlmostEqual(self.d3.value(x), (1 + 2 * x * x) / (1 - x * x) ** 2.5)

    def test_numeric(self):
        h = 1e-5
        for x in [-0.6, 0, 0.3]:
            numeric = (self.d3.value(x + h) - self.d3.value(x - h)) / (2 * h)
            self.assertAlmostEqual(self.d3.derivative().value(x), numeric, places=4)

    def test_arccos_sign(self):
        a = ArcSin().derivative().derivative()
        b = ArcCos().derivative().derivative()
        self.assertAlmostEqual(b.value(0.3), -a.value(0.3))

    def test_domain(self):
        self.assertFalse(self.d1.in_domain(1))
        self.assertEqual(self.d1.domain(), "(-1; 1)")
        with self.assertRaises(ValueError):
            self.d1.value(1)

    def test_order_setter(self):
        with self.assertRaises(ValueError):
            self.d1.order = 0
        with self.assertRaises(TypeError):
            self.d1.order = 1.5

    def test_source_setter(self):
        with self.assertRaises(ValueError):
            self.d1.source = ""

    def test_str(self):
        self.assertEqual(str(self.d2), "(1·arcsin(x))''")


if __name__ == "__main__":
    unittest.main()
