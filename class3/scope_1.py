# 关于作用域（scope）


def fun(num, lst):  # num=2, lst = [1,2]
    num = num**2  # num=4
    lst.append(num)  # lst=[1,2,4]


num = 2
lst = [1, 2]
fun(num, lst)
print(num, lst)  # 会输出什么？
