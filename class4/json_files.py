import json

# 读取 JSON 文件
file_path = "cards.json"
with open(file_path, mode="r", encoding="utf-8") as f:
    data = json.load(f)

print(data["py001"]["content"])

# 写入 JSON 文件
data["py001"]["content"] = data["py001"]["content"].replace("是", "不是")
with open(file_path, mode="w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
