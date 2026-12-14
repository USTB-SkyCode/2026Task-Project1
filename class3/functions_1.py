a = 3
b = 5
c = 4


def sq(x, pow=2):
    return x**pow


# x**3 + y**3 == z**3 超级直角三角形


# positional arguments 位置参数、固定参数、required arguments 必须参数
# keyword arguments 关键字参数、optional arguments 可选参数
def fun(x, y, z, pow=2):  # 形式参数列表
    return sq(x, pow) + sq(y, pow) == sq(z, pow)


if fun(a, b, c):
    print("是直角三角形，长边为 c")
elif fun(a, c, b):
    print("是直角三角形，长边为 b")
elif fun(b, c, a):
    print("是直角三角形，长边为 a")
else:
    print("不是直角三角形")

if fun(a, b, c, 3):
    print("是超级直角三角形，长边为 c")
elif fun(a, c, b, 3):
    print("是超级直角三角形，长边为 b")
elif fun(b, c, a, 3):
    print("是超级直角三角形，长边为 a")
else:
    print("不是超级直角三角形")

# 关于多条返回分支：


def which(x, y, z):
    if fun(x, y, z):
        return 3
    elif fun(x, z, y):
        return 2
    elif fun(y, z, x):
        return 1
    else:
        raise ValueError("这根本不是直角三角形")


print("第", which(a, b, c), "条边是长边")
