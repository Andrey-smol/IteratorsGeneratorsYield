
class FlatIterator:

    def __init__(self, list_of_list):
        self.list_ = list_of_list
        self.items = len(self.list_)

    def __iter__(self):
        self.cursor = 0
        self.cursor_into_item = 0
        return self

    def __next__(self):
        if self.cursor_into_item >= len(self.list_[self.cursor]):
            self.cursor_into_item = 0
            self.cursor += 1
            if self.cursor >= self.items:
                raise StopIteration
        item = self.list_[self.cursor][self.cursor_into_item]
        self.cursor_into_item += 1
        return item


def test_1():

    list_of_lists_1 = [
        ['a', 'b', 'c'],
        ['d', 'e', 'f', 'h', False],
        [1, 2, None]
    ]
    # for flat_iterator_item in FlatIterator(list_of_lists_1):
    #     print(flat_iterator_item)

    for flat_iterator_item, check_item in zip(
            FlatIterator(list_of_lists_1),
            ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]
    ):

        assert flat_iterator_item == check_item

    assert list(FlatIterator(list_of_lists_1)) == ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]
