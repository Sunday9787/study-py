# /usr/bin/env python3

from dataclasses import dataclass
from typing import TypedDict

from pydantic import BaseModel


class User(TypedDict):
    name: str
    age: int
    id: int


data: User = {"name": "张三", "age": 30, "id": 0}
print(data.get("name"))

# 普通遍历
for key, value in data.items():
    # 1. f-string 格式化
    print(f"键：{key} 值：{value}")
    # 2. format 方法格式化
    print("键：{} 值：{}".format(key, value))
    # 3. % 格式化（旧式）
    print("键：%s 值：%s" % (key, value))

print(data.get("name"))


class UserEntity(BaseModel):
    name: str
    age: int
    id: int


user = UserEntity(name="张三", age=30, id=0)


print(user.age)


@dataclass
class Person:
    name: str
    age: int
    id: int


user2 = Person(name="张三", age=30, id=0)

print(user2.age)
