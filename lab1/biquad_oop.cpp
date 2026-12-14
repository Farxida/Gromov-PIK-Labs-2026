#include <iostream>
#include <string>
#include <vector>
#include <cmath>
#include <algorithm>

class BiquadraticEquation {
private:
    double a;
    double b;
    double c;
    double discriminant;
    std::vector<double> roots;

    bool to_double(const std::string& s, double& value) {
        int digits = 0;
        int dots = 0;
        for (size_t i = 0; i < s.size(); i++) {
            if (i == 0 && s[i] == '-') {
                continue;
            }
            if (s[i] >= '0' && s[i] <= '9') {
                digits++;
            } else if (s[i] == '.') {
                dots++;
            } else {
                return false;
            }
        }
        if (digits == 0 || dots > 1) {
            return false;
        }
        value = std::stod(s);
        return true;
    }

    double get_coef(int index, int argc, char* argv[], const char* prompt) {
        double value = 0;
        if (index < argc) {
            if (to_double(argv[index], value)) {
                return value;
            }
            std::cout << "Параметр \"" << argv[index] << "\" некорректен и проигнорирован." << std::endl;
        }
        std::string s;
        while (true) {
            std::cout << prompt << std::endl;
            if (!(std::cin >> s)) {
                std::cout << "Ввод прерван." << std::endl;
                exit(1);
            }
            if (to_double(s, value)) {
                return value;
            }
            std::cout << "Значение \"" << s << "\" не является числом. Повторите ввод." << std::endl;
        }
    }

public:
    BiquadraticEquation() {
        a = 0;
        b = 0;
        c = 0;
        discriminant = 0;
    }

    void get_coefs(int argc, char* argv[]) {
        a = get_coef(1, argc, argv, "Введите коэффициент A:");
        b = get_coef(2, argc, argv, "Введите коэффициент B:");
        c = get_coef(3, argc, argv, "Введите коэффициент C:");
    }

    double get_a() {
        return a;
    }

    void calculate_roots() {
        discriminant = b * b - 4 * a * c;
        std::vector<double> t_values;
        if (discriminant == 0) {
            t_values.push_back(-b / (2 * a));
        } else if (discriminant > 0) {
            t_values.push_back((-b + std::sqrt(discriminant)) / (2 * a));
            t_values.push_back((-b - std::sqrt(discriminant)) / (2 * a));
        }
        roots.clear();
        for (size_t i = 0; i < t_values.size(); i++) {
            double t = t_values[i];
            if (t > 0) {
                roots.push_back(-std::sqrt(t));
                roots.push_back(std::sqrt(t));
            } else if (t == 0) {
                roots.push_back(0);
            }
        }
        std::sort(roots.begin(), roots.end());
    }

    void print_roots() {
        std::cout << "Уравнение: " << a << "*x^4 + " << b << "*x^2 + " << c << " = 0" << std::endl;
        std::cout << "Дискриминант: " << discriminant << std::endl;
        if (roots.size() == 0) {
            std::cout << "Действительных корней нет." << std::endl;
        } else {
            std::cout << "Количество действительных корней: " << roots.size() << std::endl;
            for (size_t i = 0; i < roots.size(); i++) {
                std::cout << "x" << i + 1 << " = " << roots[i] << std::endl;
            }
        }
    }
};

int main(int argc, char* argv[]) {
    BiquadraticEquation equation;
    equation.get_coefs(argc, argv);
    if (equation.get_a() == 0) {
        std::cout << "Коэффициент A не должен быть равен нулю." << std::endl;
        return 0;
    }
    equation.calculate_roots();
    equation.print_roots();
    return 0;
}
