file_path = "sheet.csv"


def convert_csv_to_list(file_path: str):
    table = []
    with open(file_path, mode="r", encoding="utf-8") as f:
        lines = f.readlines()
        for l in lines:
            l = l.strip()
            elements = l.split(",")
            table.append(elements)
    return table


# 读取 CSV 文件
print("手工转换 CSV 为二维列表：")
print(convert_csv_to_list(file_path))

import csv

with open(file_path, mode="r", encoding="utf-8") as f:
    reader = csv.reader(f.readlines())
    print("通过 csv 库读取到的 CSV 行：")
    for i in reader:
        print(i)

# 写入 CSV 文件


def convert_list_to_csv(file_path: str, list_2d: list[list]):
    with open(file_path, mode="w", encoding="utf-8") as f:
        for row in list_2d:
            row_str = ",".join(map(str, row))
            f.write(row_str + "\n")


new_li = [["小军", 18, "北京"], ["小花", 19, "上海"]]

# convert_list_to_csv("4.csv", new_li)

with open(file_path, mode="w", encoding="utf-8") as f:
    writer = csv.writer(f, lineterminator="\n")
    writer.writerows(new_li)

print("写入 CSV 文件完成")
