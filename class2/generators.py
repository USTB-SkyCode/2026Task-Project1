# 挑战1：构造一个包含元素 1, 2, ... 99 的列表
li = []
for i in range(1, 100):
    li.append(i)
print(li)

# 挑战2：仅用一行代码，构造一个包含元素 1, 2, ... 99 的列表
li = [i for i in range(1, 100)]
print(li)
