# 进阶技巧：关于 global 关键字

a = 1


def fun():
    global a  # “声称”为全局
    a = 2  # 作修改


fun()
print(a)
