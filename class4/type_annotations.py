def fun(a: float, b: int, c: int) -> float:  # 函数的类型注解
    """这个函数的功能是求和

    :param a: 第一个参数
    :param b: 第二个参数
    :prarm c: xxx
    :returns: xyyy
    """
    return a + b + c


def fun2(li: list[int]):  # Generic 泛型 List<Integer>
    return sum(li)


a: int = 1  # 也可以给变量单独注解

print(fun2([1, 2, 3]))
