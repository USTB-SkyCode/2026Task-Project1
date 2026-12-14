# 在终端中显示文本
print("Hello, World!")

# 变量的声明
a = 1
print(a)

# 变量的修改
a = a + 1
print(a)

# 变量名规则
# 首先，变量名中间不能有空格
ABCabc = 2  # 可以包含大小写字母
abc123 = 3  # 也可以包含数字，但数字不能在开头
__abc = 4  # 也可以包含下划线

# 基元变量的互相引用
a = 1
b = a
b = 2
print(a)  # 发现 a 仍然是 1
# int, float, bool, str 等基元类型的变量在赋值时是值传递，互相之间不会影响

# 对象变量的交叉引用
li = [1, 3, 5, 7]
li2 = li
li2.append(9)  # 追加元素 9
li2.remove(1)  # 删除元素 1
print(li)  # 发现 li 也会被修改，因为 li 和 li2 引用的是同一个列表对象
# list, tuple, set, dict 等对象类型的变量在赋值时是引用传递，互相之间会影响
