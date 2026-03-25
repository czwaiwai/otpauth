"""
测试主模块
"""

import sys
import os

# 添加 src 目录到 Python 路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

import tkinter as tk
from otpauth.ui.main_window import MainWindow


def test_main_window_creation():
    """测试主窗口创建"""
    root = tk.Tk()
    app = MainWindow(root)

    # 验证窗口标题
    assert root.title() == "OTPAuth"

    # 验证窗口尺寸
    geometry = root.geometry()
    assert "600x400" in geometry

    # 验证最小尺寸
    min_size = root.minsize()
    assert min_size == (400, 300)

    # 销毁窗口
    root.destroy()

    print("✓ 主窗口创建测试通过")


def test_main_window_ui_elements():
    """测试主窗口 UI 元素"""
    root = tk.Tk()
    app = MainWindow(root)

    # 验证状态栏存在
    assert hasattr(app, 'status_label')
    assert app.status_label['text'] == "就绪"

    # 销毁窗口
    root.destroy()

    print("✓ UI 元素测试通过")


def test_button_callbacks():
    """测试按钮回调"""
    root = tk.Tk()
    app = MainWindow(root)

    # 测试添加账户按钮
    app._on_add_account()
    assert "添加账户功能待实现" in app.status_label['text']

    # 测试设置按钮
    app._on_settings()
    assert "设置功能待实现" in app.status_label['text']

    # 销毁窗口
    root.destroy()

    print("✓ 按钮回调测试通过")


if __name__ == "__main__":
    print("开始测试主窗口...")
    test_main_window_creation()
    test_main_window_ui_elements()
    test_button_callbacks()
    print("\n所有测试通过！✓")

