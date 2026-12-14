def order(x):
    return 0 if x % 2 != 0 else 1


li = [1, 9, 1, 9, 8, 1, 0]

li.sort(key=order)
# 或者直接写成：
li.sort(key=lambda x: 0 if x % 2 != 0 else 1)  # lambda 匿名函数

print(li)
