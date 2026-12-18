import json
import sys
from random import randint

from field import field
from unique import Unique
from print_result import print_result
from cm_timer import cm_timer_1

path = sys.argv[1]

with open(path, encoding='utf-8') as f:
    data = json.load(f)


@print_result
def f1(arg):
    return sorted(Unique(filter(lambda x: x.lower().startswith('менеджер'), field(arg, 'job-name')), ignore_case=True), key=lambda x: (len(x.split()), x.lower()))


@print_result
def f2(arg):
    return list(filter(lambda x: len(x.split()) <= 2, arg))


@print_result
def f3(arg):
    return list(map(lambda x: 'Senior ' + x, arg))


@print_result
def f4(arg):
    salaries = sorted(randint(100000, 200000) for i in range(len(arg)))
    return [f'{name}, зарплата {salary} руб.' for name, salary in zip(arg, salaries)]


if __name__ == '__main__':
    with cm_timer_1():
        f4(f3(f2(f1(data))))
