cards = [
    "Python 是解释型编程语言。",
    "C++ 是编译型编程语言。",
    "Python 和 C++ 都是高级编程语言。",
    "Python 变量是动态类型的。",
    "C++ 变量是静态类型的。",
]

print(cards)

# 挑战1：输出所有卡片内容

for c in cards:
    print(c)

# 挑战2：找出包含“Python”的卡片内容

for c in cards:
    if "Python" in c:
        print(c)

# 挑战3：找出包含“Python”但不包含“C++”的卡片内容

for c in cards:
    if "Python" in c and "C++" not in c:
        print(c)

# 挑战4：找出第一个包含“Python”的卡片内容
for c in cards:
    if "Python" in c:
        print(c)
        break
