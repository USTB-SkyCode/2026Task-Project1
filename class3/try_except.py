while True:
    a = input("请输入一个小于100的整数：")
    try:
        num = int(a)
        if num >= 100:
            raise ValueError("必须小于100")
        break
    except ValueError as e:
        print("输入错误", "因为", e)
