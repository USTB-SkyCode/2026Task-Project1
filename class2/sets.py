sentence = "I am a Python programmer and I love Python"

# 挑战1：将 sentence 转换为一个 words 列表，列表中的每个元素是 sentence 中的一个单词
words = sentence.split()
print(words)

for w in words:
    print(w)

# 挑战2：不重复地输出 words 中出现过的所有单词（多种方法）
words_set = set(words)
print(words_set)

for w in words_set:
    print(w)
