# 数组
data = [1, 2, 3]

# 普通遍历
print("普通遍历")
for item in data:
    print("值", item)

# 带索引的遍历
print("\n带索引的遍历")
for index, item in enumerate(data):
    print("值", item, "下标:", index)

# 删除下标为1的元素
data.pop(1)
print("\n删除元素后的列表:", data)

# 获取元素3的下标
index = data.index(3)
print("\n获取元素3的下标:", index)

# 添加元素 append
data.append(4)
print("\n添加元素4后的列表:", data)
