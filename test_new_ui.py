"""
测试新的 UI 功能
"""

import sys
import os

# 添加 src 目录到 Python 路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from otpauth.main import main

if __name__ == "__main__":
    print("=" * 50)
    print("OTPAuth 应用启动")
    print("=" * 50)
    print()
    print("功能说明：")
    print("1. 点击菜单栏 '文件' -> '添加账户' 添加新账户")
    print("2. 输入发行方、账户名和 Base32 密钥")
    print("3. 表格会显示账户名、6位动态码和复制按钮")
    print("4. 双击表格行或点击复制按钮可复制动态码")
    print("5. 动态码每秒自动更新")
    print("6. 可以通过菜单删除或清空账户")
    print()
    print("测试密钥（Base32）：JBSWY3DPEHPK3PXP")
    print()
    print("=" * 50)
    print()
    main()

