# !/usr/bin python3
from urllib import request

file = request.urlopen("https://www.runoob.com/python3/python-urllib.html")

with open("./public/test.html", "wb") as f:
    f.write(file.read())  # 将网页保存为本地文件
