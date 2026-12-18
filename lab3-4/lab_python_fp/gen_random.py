from random import randint


def gen_random(num_count, begin, end):
    current = begin
    for i in range(num_count):
        current = max(current, randint(begin, end))
        yield current


if __name__ == '__main__':
    print('gen_random(5, 1, 3):', list(gen_random(5, 1, 3)))
    print('gen_random(10, 1, 100):', list(gen_random(10, 1, 100)))
    print('gen_random(10, -50, 50):', list(gen_random(10, -50, 50)))
