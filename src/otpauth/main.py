"""
OTPAuth 应用入口
"""

import tkinter as tk
from otpauth.ui.main_window import MainWindow


def main():
    """应用主入口"""
    # 创建根窗口
    root = tk.Tk()

    # 创建主窗口应用
    app = MainWindow(root)

    # 显示窗口
    app.show()


if __name__ == "__main__":
    main()

