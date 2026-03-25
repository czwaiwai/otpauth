"""
测试 UI V3 - 界面美化版本
"""

import sys
import os

# 添加 src 目录到 Python 路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from otpauth.main import main

if __name__ == "__main__":
    print("=" * 60)
    print("OTPAuth UI V3 - 界面美化版本")
    print("=" * 60)
    print()
    print("更新内容：")
    print("✓ 缩小表格边距（20px → 10px）")
    print("✓ 扩大表格字体（12pt → 14pt）")
    print("✓ 扩大表头字体（11pt → 13pt）")
    print("✓ 去掉状态栏边框")
    print("✓ 缩小状态栏与表格间距（20px → 10px）")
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

