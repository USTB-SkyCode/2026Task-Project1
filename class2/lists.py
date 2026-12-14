li = [1, 3, 5, 7]

# 挑战1：输出列表 li 的所有元素的平方
for i in li:
    print(i * i)

# 挑战2：输出当前 li 的第一个元素和最后一个元素
# 1. 所有索引从 0 开始，索引 0 表示第一个元素
# 2. 负数索引表示 长度减去该值的绝对值
print(li[0])
print(li[-1])

# 挑战3：向 li 末尾追加元素 9
li.append(9)
print(li)

# 挑战4：在 li 中删除元素 1
li.remove(1)
print(li)

# 挑战5：在元素 5 前面插入元素 4
i = li.index(5)
li.insert(i, 4)
print(li)

# 挑战6：截取 li 中第 2、3、4 个元素组成新列表
li2 = [li[1]] + [li[2]] + [li[3]]
li2 = li[1:4]
print(li2)

# 挑战7：将 li 中的元素顺序反转
li3 = li.copy()
li3.reverse()
print(li3)

print(list(reversed(li)))

# 挑战8：移除列表中所有指定值
li4 = [1, 1, 4, 5, 1, 4]
while 1 in li4:
    li4.remove(1)
print(li4)
