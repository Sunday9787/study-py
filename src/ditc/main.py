#!/usr/bin python3

from typing import NotRequired, TypedDict


class User(TypedDict):
    name: NotRequired[str]


data: User = {"name": "至尊宝"}

print(data)  # 输出：{'name': '至尊宝'}

data2 = data.copy()  # 返回一个浅复制的字典

print(data2)  # 输出：{'name': '至尊宝'}

print(data.get("name"))  # 输出：至尊宝

for key, value in data.items():
    print(key, value)  # 输出：name 至尊宝

for key in data.keys():
    print(key)  # 输出：name

for value in data.values():
    print(value)  # 输出：至尊宝

# 删除 键

del data["name"]
