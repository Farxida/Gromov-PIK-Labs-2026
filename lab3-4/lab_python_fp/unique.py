from gen_random import gen_random


class Unique(object):
    def __init__(self, items, **kwargs):
        self.ignore_case = kwargs.get('ignore_case', False)
        self.items = list(items)
        self.index = len(self.items)
        self.seen = set()

    def __next__(self):
        while self.index > 0:
            self.index -= 1
            item = self.items[self.index]
            key = item
            if self.ignore_case and isinstance(item, str):
                key = item.lower()
            if key not in self.seen:
                self.seen.add(key)
                return item
        raise StopIteration

    def __iter__(self):
        return self


if __name__ == '__main__':
    data = [1, 1, 1, 1, 1, 2, 2, 2, 2, 2]
    print(data, '->', list(Unique(data)))

    data = [3, 1, 2, 1, 3, 4]
    print(data, '->', list(Unique(data)))

    data = gen_random(10, 1, 5)
    print('gen_random(10, 1, 5) ->', list(Unique(data)))

    data = ['a', 'A', 'b', 'B', 'a', 'A', 'b', 'B']
    print(data, '->', list(Unique(data)))
    print(data, 'ignore_case=True ->', list(Unique(data, ignore_case=True)))
