"""
测试应用启动脚本
"""

import sys
import os

# 添加 src 目录到 Python 路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from otpauth.main import main

if __name__ == "__main__":
    print("正在启动 OTPAuth 应用...")
    print("如果窗口正常显示，说明应用启动成功！")
    main()

