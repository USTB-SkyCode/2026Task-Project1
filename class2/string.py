# 挑战1：在两行中输入两个数字，输出它们的和
# a = input()
# b = input()

# print(float(a) + float(b))

# 挑战2：在一行中输入两个数字，用空格隔开，输出它们的和

c = input()
d, e = c.split(",")

print(int(d) + int(e))
