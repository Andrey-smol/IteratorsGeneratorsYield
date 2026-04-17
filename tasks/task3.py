from collections.abc import Iterable


class FlatIterator:

    def __init__(self, list_of_list):
        self.stack = [(iter(list_of_list),)]  # стек итераторов

    def __iter__(self):
        return self

    def __next__(self):
        while self.stack:
            try:
                item = next(self.stack[-1][0])
            except StopIteration:
                self.stack.pop()
                continue

            if isinstance(item, Iterable) and not isinstance(item, (str, bytes)):
                self.stack.append((iter(item),))
                continue
            return item
        raise StopIteration


def test_3():
    list_of_lists_2 = [
        [['a'], ['b', 'c']],
        ['d', 'e', [['f'], 'h'], False],
        [1, 2, None, [[[[['!']]]]], []]
    ]

    # for flat_iterator_item in FlatIterator(list_of_lists_2):
    #     print(flat_iterator_item)

    for flat_iterator_item, check_item in zip(
            FlatIterator(list_of_lists_2),
            ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None, '!']
    ):
        assert flat_iterator_item == check_item

    assert list(FlatIterator(list_of_lists_2)) == ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None, '!']
