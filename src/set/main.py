data = {1, 2, 3, 4, 5}

print(data)

for item in data:
    print(item)  # 输出：1 2 3 4 5

data.add(6)  # 添加元素
print(data)  # 输出：{1, 2, 3, 4, 5, 6}

data.add(3)  # 添加已存在的元素，不会重复添加
print(data)  # 输出：{1, 2, 3, 4, 5, 6}

data.clear()  # 清空集合
print(len(data))  # 输出：0
