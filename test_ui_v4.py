"""
测试 UI V4 - 表格优化版本
"""

import sys
import os

# 添加 src 目录到 Python 路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from otpauth.main import main

if __name__ == "__main__":
    print("=" * 60)
    print("OTPAuth UI V4 - 表格优化版本")
    print("=" * 60)
    print()
    print("更新内容：")
    print("✓ 表头文字全部居中对齐")
    print("✓ 增加行间距（rowheight=40px）")
    print("✓ 调整窗口大小（默认显示4条数据）")
    print()
    print("界面特点：")
    print("• 窗口高度：320px")
    print("• 表格高度：4行")
    print("• 行高：40px")
    print("• 表头：全部居中对齐")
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

