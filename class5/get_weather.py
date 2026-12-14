# pip install requests
import requests

# 获得天气信息
url = "https://www.nmc.cn/rest/weather?stationid=Wqsps"

req = requests.get(url)

data = req.json()

print("北京当前的体感温度是：", data["data"]["real"]["weather"]["feelst"], "摄氏度")

# 提取图片
import re

pattern = r"https:\/\/image\.nmc\.cn\/assets\/img\/w\/.*\.png"

html = requests.get("https://www.nmc.cn/publish/forecast.html")

m = re.search(pattern, html.text)

print("找到的任意一张图片：", m)

# 下载图片
image_url = "https://image.nmc.cn/assets/img/w/32x32/2/0.png"

req = requests.get(image_url)

with open("0.png", "wb") as f:
    f.write(req.content)
    print("下载成功")
