age = 18

if age > 25:
    print("大于 25")
elif age < 10:
    print("小于10")
else:
    print("都不满足")

match age:
    case 18:
        print("ok")
    case 20:
        print("no ok")
