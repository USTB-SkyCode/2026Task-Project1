# pip install pillow
from PIL import Image

# 打开图像
img = Image.open("0.png")

# 获取图像宽高、色彩模式
print(img.width, img.height, img.mode)

# img.show(title="Hello")

# 按像素读取图像
px = img.load()

print(px[0, 0])  # x, y

# 按像素修改图像
for i in range(img.width):
    px[i, i] = (255, 0, 0, 255)  # 红色

# 缩放图像
img = img.resize((100, 100), resample=Image.Resampling.BILINEAR)

# 保存图像
img.save("0_edited.png")

# 新建图像
img = Image.new("RGBA", (1024, 1024), (0, 255, 0, 255))

img.save("0_created.png")
