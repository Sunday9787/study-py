#! /usr/bin python3

from functools import reduce

numbers = [1, 2, 3, 4, 5]

value = reduce(lambda x, y: x + y, numbers)

print(value)  # 输出：15

mapped = list(map(lambda x: x + 1, numbers))
print(mapped)  # 输出：[2, 3, 4, 5, 6]
