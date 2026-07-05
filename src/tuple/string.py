# /usr/bin/env python3


from typing import Annotated

tupl1: Annotated[tuple[str, str, int], "元组1"] = ("至尊宝", "男", 25)

tupl2: Annotated[tuple[str, str, int], "元组2"] = ("紫霞仙子", "女", 20)

# 元组 范围输出
print("\n元组 范围输出:")

print(tupl1[0:2])  # 输出：('至尊宝', '男')
print(tupl1[1:3])  # 输出：('男', 25)
print(tupl1[2:3])  # 输出：(25,)

# 元组合并
print(tupl1 + tupl2)  # 输出：('至尊宝', '男', 25, '紫霞仙子', '女', 20)

# 旧式格式化
print("姓名:%s, 性别:%s, 年龄:%s" % tupl1)

# f-string 格式化
print(f"姓名:{tupl1[0]}, 性别:{tupl1[1]}, 年龄:{tupl1[2]}")

# 元组遍历
for item in tupl1:
    if isinstance(item, int):
        print("%s是整数" % item)
    print(item)

# 元组长度
print("元组长度", len(tupl1))  # 输出：3
# 返回元组中元素最大值。
print("元组最大值", max((1, 2, 3, 4)))  # 输出：4
# 返回元组中元素最小值。
print("元组最小值", min((1, 2, 3, 4)))  # 输出：1

print(tuple(["a", "b", "c"]))  # 输出：('a', 'b', 'c')
print(tuple({"a": 1, "b": 2, "c": 3}.keys()))  # 输出：('a', 'b', 'c')
print(tuple({"a": 1, "b": 2, "c": 3}.values()))  # 输出：('1', '2', '3')

# 元组解包
print("\n元组解包:")
name, gender, age = tupl1
print("元组解包", name, gender, age)  # 输出：('孙悟空', '男', 30)

# 元组嵌套
print("\n元组嵌套:")
tupl3: Annotated[tuple[str, tuple[str, str], int], "元组3"] = (
    "至尊宝",
    ("紫霞仙子", "女"),
    25,
)
print("元组嵌套", tupl3)  # 输出：('至尊宝', ('紫霞仙子', '女'), 25)

# 元组嵌套解包
print("\n元组嵌套解包:")

name, (lover, gender), age = tupl3
print(
    "元组嵌套解包", name, lover, gender, age
)  # 输出：('至尊宝', '紫霞仙子', '女', 25)

# 元组嵌套遍历
print("\n元组嵌套遍历:")

for item in tupl3:
    if isinstance(item, tuple):
        for sub_item in item:
            print("元组嵌套遍历", sub_item)
    else:
        print("元组嵌套遍历", item)

# 元组可以作为键
print("\n元组可以作为键:")

location1 = ("北京", 93.5, 39.9)
location2 = ("上海", 121.5, 31.2)

weather_data = {location1: "北京-晴", location2: "上海-多云"}

print(weather_data.get(location1))  # 输出：北京-晴
print(weather_data.get(location2))  # 输出：上海-多云
