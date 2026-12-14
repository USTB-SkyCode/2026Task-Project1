# 实现一个知识卡片录入-查找系统

# 已有的知识卡片
cards = {
    # 与之前课程不同，这里使用了二维字典来存储卡片。
    # 每个卡片有一个 id 键，例如 "py001"，随后跟着对应的子字典。
    # 卡片id: 卡片子字典
    "py001": {
        "type": "语言",
        "content": "Python 是解释型编程语言。",
        "mastered": False,
    },
    "cpp001": {"type": "语言", "content": "C++ 是编译型编程语言。", "mastered": True},
    "py002": {
        "type": "变量",
        "content": "Python 变量是动态类型的。",
        "mastered": False,
    },
    "cpp002": {"type": "变量", "content": "C++ 变量是静态类型的。", "mastered": True},
}


def is_card_exist(card_id):
    """此函数的功能是判断传入的 card_id 是否已存在于 cards 的键中，如果存在则返回 True，否则返回 False。"""
    return card_id in cards


def is_card_match(card_id, word, precise=False):
    """此函数的功能是判断传入的 card_id 对应的卡片 content 是否匹配关键字 word。
    如果 precise 为 True，则要求内容精确匹配（文本完全相等），否则只需模糊匹配（部分文本包含）。
    函数返回 True 或 False。
    """
    # ...补全你的代码... 见下方【任务3】


while True:
    operation = input("请输入操作类型（a=录入,f=查找,s=搜索,q=退出）：")

    if operation == "a":  # 录入新知识卡片
        card_id = input("请输入卡片id：")
        card_type = input("请输入卡片分类：")
        card_content = input("请输入卡片内容：")
        card_mastered = input("是否掌握（0表示未掌握，1表示已掌握）：") != "0"

        # 【任务1】通过调用 is_card_exist 来实现：如果所给 card_id 已存在于 cards 中，则提示用户该卡片已存在，并跳过本次录入。
        # ...补全你的代码...

        # 将新卡片加入
        cards[card_id] = {
            "type": card_type,
            "content": card_content,
            "mastered": card_mastered,
        }
        print("当前一共有", len(cards), "张知识卡片。")

    elif operation == "f":  # 查找知识卡片
        card_id = input("请输入要查找的卡片id：")

        # 【任务2】通过使用 try-except 语句捕获 KeyError 来实现，如果 cards 的键中找不到 card_id，
        # 则提示用户该卡片不存在，否则输出卡片的分类、内容和是否掌握的情况。
        # ...补全你的代码...

    elif operation == "s":  # 按内容搜索知识卡片
        word = input("请输入要搜索的关键字：")
        precise = input("是否精确搜索（1=精确搜索，0=模糊搜索）：")

        if precise not in ["0", "1"]:
            print("输入有误。")
            continue

        for c in cards:
            # 【任务3】通过调用 is_card_match 输出符合条件的卡片的分类、内容和是否掌握的情况。
            ...  # ...补全你的代码...

        print("查找完毕")

        # 【任务4】修改上方代码，使其实现统计和输出找到的卡片的数量的功能。

    elif operation == "q":
        print("已退出")
        break

    else:
        print("输入有误，请重新输入。")
