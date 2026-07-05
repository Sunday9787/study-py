from pathlib import Path

import yaml

filepath = Path.cwd().joinpath("config.yaml")
with open(filepath, "r+", encoding="utf-8") as f:
    config = yaml.safe_load(f)

print(config)

data = {"name": "至尊宝", "age": 25, "job": "程序员"}

with open(filepath, "a+") as f:
    yaml.dump(data, f, encoding="utf-8", allow_unicode=True)
    print("写入成功")
