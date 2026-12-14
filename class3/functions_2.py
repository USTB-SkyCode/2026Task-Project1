text = "a"


def f(n):  # 阶乘
    global text
    text += "b"

    if n == 0:
        return 1
    else:
        return f(n - 1) * n


def print_text():
    print(text)


if __name__ == "__main__":
    print("阶乘结果是：", f(5))
    print("text 变量当前值是：", text)
