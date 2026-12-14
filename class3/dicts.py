# 将 cards 更好地进行表达

# key, value 键值对
cards = [
    # 知识卡分类, 知识卡内容, 是否掌握
    {"type": "语言", "content": "Python 是解释型编程语言。", "mastered": False},
    {"type": "语言", "content": "C++ 是编译型编程语言。", "mastered": True},
    {"type": "语言", "content": "Python 和 C++ 都是高级编程语言。", "mastered": True},
    {"type": "变量", "content": "Python 变量是动态类型的。", "mastered": False},
    {"type": "变量", "content": "C++ 变量是静态类型的。", "mastered": True},
]

# 输出所有的分类是“变量”的卡片内容
for c in cards:
    if c["type"] == "变量":
        print(c["content"])

# 输出所有的分类是“语言”且未掌握的卡片内容
for c in cards:
    if c["type"] == "语言" and not c["mastered"]:
        print(c["content"])

# 输出所有键、所有值
for c in cards:
    for k, v in c.items():
        print(k, v)

# 字典并集
c = cards[0]
c_new = {"date": "2026-1-1"}
c_combined = c | c_new

print(c_combined)
