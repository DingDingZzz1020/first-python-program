"""
我的第一个小程序：亚马逊主图助手
====================================
功能：
1. 批量生成规范的主图文件名
2. 检查图片尺寸是否符合亚马逊要求

知识点：变量、列表、循环、字符串处理、条件判断、函数
"""

# ========== 功能 1：批量生成文件名 ==========

def generate_filenames(product, angles):
    """根据产品名和角度列表，生成规范的文件名"""
    results = []
    name_part = product.replace(" ", "-")   # 空格换成连字符
    for i, angle in enumerate(angles, start=1):
        number = f"{i:02d}"                   # 序号补零：1 -> 01
        filename = f"{name_part}_{angle}_{number}.jpg"
        results.append(filename)
    return results


# ========== 功能 2：检查尺寸是否合规 ==========

def check_size(width, height):
    """检查图片尺寸，返回是否合规"""
    MIN_SIZE = 1600                          # 亚马逊要求最长边至少 1600px
    longest = max(width, height)
    if longest >= MIN_SIZE:
        return "合规"
    else:
        return "不合规"


# ========== 主程序：调用上面的功能 ==========

print("=" * 50)
print("亚马逊主图助手 v1.0")
print("=" * 50)

# 产品信息
product_name = "Square Ceramic Baking Dish"
angles = ["main", "top-view", "side", "in-use", "dimensions"]

# 执行功能 1
print("\n【功能 1】批量生成规范文件名\n")
filenames = generate_filenames(product_name, angles)
for name in filenames:
    print("  " + name)

# 执行功能 2
print("\n【功能 2】检查图片尺寸是否合规\n")
images = [
    ("main_01.jpg", 2000, 2000),
    ("top-view_02.jpg", 1200, 1200),
    ("side_03.jpg", 1600, 1200),
    ("in-use_04.jpg", 500, 500),
]
for name, width, height in images:
    result = check_size(width, height)
    print(f"  {name}: {width}x{height} -> {result}")

print("\n" + "=" * 50)
print(f"完成！共生成 {len(filenames)} 个文件名，检查了 {len(images)} 张图片")
print("=" * 50)
