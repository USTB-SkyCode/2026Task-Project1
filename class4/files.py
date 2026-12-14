# 路径的表示
# 绝对路径
"C:\\path\\to\\your\\file"  # 注意这里的转义符

"C:/path/to/your/file"
r"C:\path\to\your\file"

# 相对路径
"fa/fb/text.txt"
"./fa/fb/text.txt"  # . 是当前目录
"../fa/fb/text.txt"  # .. 是上级目录

# 文件的写入
with open("text_new.txt", mode="w", encoding="utf-8") as f:
    f.write("文本")
    f.writelines(["第一行\n", "第二行\n"])
    print("写新文件 text_new.txt 完成")

# 文件的读取
with open("text.txt", mode="r", encoding="utf-8") as f:
    b = f.readline()
    print("text.txt 的第一行：", b)
