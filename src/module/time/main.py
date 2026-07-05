import time

"""
时间 格式化
"""

# 时间戳
timestamp = time.time()
print(timestamp)

# 结构化时间
struct_time = time.localtime()
print("结构化时间", struct_time)

# 格式化时间
print("Local:", time.strftime("%Y-%m-%d %H:%M:%S"))

# UTC 时间
print("UTC:", time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime()))


"""
时间转换

时间格式化指令表
指令	含义	示例
%Y	年份（4位）	2024
%y	年份（2位）	24
%m	月份（01-12）	01
%d	日期（01-31）	04
%H	小时（00-23）	14
%I	小时（01-12）	02
%M	分钟（00-59）	30
%S	秒（00-59）	45
%A	星期（完整）	Thursday
%a	星期（缩写）	Thu
%B	月份（完整）	January
%b	月份（缩写）	Jan
%p	AM/PM	PM
%j	年中第几天（001-366）	004
%U	年中第几周（00-53）	01
%w	星期（0-6, 0=周日）	4
%x	本地日期	01/04/24
%X	本地时间	10:30:45
"""

# 常用格式
formats = {
    "完整时间": "%Y-%m-%d %H:%M:%S",
    "日期": "%Y-%m-%d",
    "时间": "%H:%M:%S",
    "年月日": "%Y年%m月%d日",
    "星期": "%A",
    "月日": "%m/%d",
    "时间戳格式": "%Y%m%d_%H%M%S",
}

for name, fmt in formats.items():
    print(f"{name}: {time.strftime(fmt)}")
