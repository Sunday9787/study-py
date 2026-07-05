#!/usr/bin python3
from dataclasses import dataclass


@dataclass
class Message:
    id: int
    content: str
    _hidden = "This is a private property"

    @property
    def hi(self):
        # print(self._hidden)
        return "This is a private method"


@dataclass
class AiMessage(Message):
    def output(self):
        return f"Message ID: {self.id}, Content: {self.content}"


data = AiMessage(id=1, content="Hello, World!")

print(data.output())  # 输出: Message ID: 1, Content: Hello, World!
print(data.hi)  # 输出: This is a private method
