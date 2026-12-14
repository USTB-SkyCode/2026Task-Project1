# 挑战1：从 0 数到 9
i = 0
while i <= 9:  # while 的意思是“每当”
    print(i)
    i = i + 1

# range 构造体的语法：
# 变体1：(结束) --> 默认从 0 开始，步长 1
# 变体2：(开始, 结束) --> 默认步长 1
# 变体3：(开始, 结束, 步长) --> 完整版

for i in range(10):  # 或者 range(0, 10) 或者 range(0, 10, 1)
    print(i)

# 挑战2：从 9 数到 0

i = 9
while i >= 0:
    print(i)
    i = i - 1

for i in range(9, -1, -1):  # 第三个参数 -1 是步长
    print(i)

# 挑战3：从 0 开始，每隔 3 个数，输出到 9（多种写法）

i = 0
while i <= 9:
    print(i)
    i = i + 3

i = 0
while i <= 3:
    print(i * 3)
    i = i + 1

for i in range(10):
    if i % 3 == 0:
        print(i)

for i in range(0, 10, 3):
    print(i)

for i in range(10):
    if i % 3 != 0:
        continue  # 跳过本次循环
    print(i)

# 挑战4：从 0 开始，遇到 7 就停止输出

for i in range(9999999):
    print(i)
    if i == 7:
        break  # 打断整个循环

# 挑战5：输出如下的内容
# 0
# 0 1
# 0 1 2
# 0 1 2 3
# ...

for i in range(5):  # 试一试：把 5 改成更大的任意数值
    for j in range(i + 1):  # 思考：为什么用了 +1？
        print(j, end=" ")  # 试一试：把 end="..." 的内容改成其他字符
    print()  # 为了打印换行

# 挑战6（作业3/3）：输出如下的内容（留给大家实现）
# 0
# 1 2
# 3 4 5
# 6 7 8 9
# 10 11 12 13 14
# ...
