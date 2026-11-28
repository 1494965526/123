b=["sj"]
def j(b):
    b.append(input())
    return b

def s(a):
    value = input()
    if value in a:
        a.remove(value)
    else:
        print("没找到")
    return a

def d(c):
    v = input()
    if v in c:
        index = c.index(v)
        print(f"{v}的下标是{index}")
        return index
    else:
        print("没找到")
        return -1

print("请输入数字:1，显示，2加，3删，4标，5退出")
while True:
    m = input()
    match m:
        case "1":
            print(b)
        case "2":
            print("输入要加的内容")
            j(b)
        case "3":
            print("输入要删除的内容")
            s(b)
        case "4":
            print("输入要查找的内容")
            d(b)
        case "5":
            print("退出")
            break
        case _:
            print("请输入1到5")