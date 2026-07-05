import os
import pathlib

print(os.name)
print(os.uname())

print(os.getcwd())
print(pathlib.Path.cwd())
print(pathlib.Path.absolute(pathlib.Path("./public")))

print(os.listdir("./"))
files = filter(lambda p: os.path.isfile(p), os.listdir("./"))

print(list(files))

# 列表推导式

print([x for x in os.listdir("./") if os.path.isfile(x) and x.endswith(".py")])
