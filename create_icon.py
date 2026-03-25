# 创建简单的图标文件（使用纯Python）
import struct

def create_simple_ico():
    """创建一个简单的ICO图标文件"""
    # ICO文件格式头部
    ico_header = struct.pack('<HHH', 0, 1, 1)  # 保留字, 类型(1=ICO), 图像数量
    
    # 图像目录条目
    width = 32
    height = 32
    color_planes = 1
    bits_per_pixel = 32
    image_size = width * height * 4 + 40  # BMP头 + RGBA数据
    image_offset = 22  # 头部大小
    
    dir_entry = struct.pack('<BBBBHHLL', 
        width, height, 0, 0,  # 宽度, 高度, 颜色数, 保留
        color_planes, bits_per_pixel,  # 颜色平面数, 每像素位数
        image_size, image_offset  # 图像大小, 图像偏移
    )
    
    # BMP信息头
    bmp_header = struct.pack('<LLLHHLLLLLL',
        40,  # 信息头大小
        width, height,  # 宽度, 高度
        color_planes, bits_per_pixel,  # 颜色平面数, 每像素位数
        0, 0, 0, 0, 0, 0  # 压缩类型, 图像大小, X分辨率, Y分辨率, 使用颜色数, 重要颜色数
    )
    
    # 创建简单的蓝色图像数据（32x32像素，蓝色背景）
    image_data = b''
    for y in range(height):
        for x in range(width):
            # BGRA格式 (蓝色, 绿色, 红色, Alpha)
            b = 200  # 蓝色
            g = 100  # 绿色
            r = 50   # 红色
            a = 255  # Alpha
            image_data += struct.pack('BBBB', b, g, r, a)
    
    # 组合所有数据
    ico_data = ico_header + dir_entry + bmp_header + image_data
    
    return ico_data

if __name__ == "__main__":
    # 创建图标文件
    ico_data = create_simple_ico()
    
    # 确保目录存在
    import os
    os.makedirs("src/otpauth/assets", exist_ok=True)
    
    # 写入文件
    with open("src/otpauth/assets/logo.ico", "wb") as f:
        f.write(ico_data)
    
    print("✓ 创建图标文件: src/otpauth/assets/logo.ico")