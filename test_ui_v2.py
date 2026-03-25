"""
测试 UI V2 更新
"""

import sys
import os

# 添加 src 目录到 Python 路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from otpauth.main import main

if __name__ == "__main__":
    print("=" * 60)
    print("OTPAuth UI V2 - 界面优化版本")
    print("=" * 60)
    print()
    print("更新内容：")
    print("✓ 标题移到标题栏")
    print("✓ 移除复制按钮，改为倒计时显示")
    print("✓ 单击表格行即可复制动态码")
    print("✓ 表格字体增大（12pt）")
    print()
    print("使用方法：")
    print("1. 点击菜单栏 '文件' -> '添加账户' 添加新账户")
    print("2. 单击表格行即可复制动态码")
    print("3. 倒计时列显示 OTP 码剩余有效时间")
    print()
    print("测试密钥（Base32）：JBSWY3DPEHPK3PXP")
    print()
    print("=" * 60)
    print()
    main()

