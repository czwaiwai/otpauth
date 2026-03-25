"""
测试 UI V5 - 表格边框和间距优化版本
"""

import sys
import os

# 添加 src 目录到 Python 路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from otpauth.main import main

if __name__ == "__main__":
    print("=" * 60)
    print("OTPAuth UI V5 - 表格边框和间距优化版本")
    print("=" * 60)
    print()
    print("更新内容：")
    print("✓ 添加表格边框（1px 实线）")
    print("✓ 添加表头间距（padding=(10, 10)）")
    print("✓ 表头和内容间距一致")
    print("✓ 优化选中效果（浅蓝色高亮）")
    print()
    print("界面特点：")
    print("• 表格内容有边框分隔")
    print("• 表头有独立边框和间距")
    print("• 选中行高亮显示")
    print("• 表头悬停效果")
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

