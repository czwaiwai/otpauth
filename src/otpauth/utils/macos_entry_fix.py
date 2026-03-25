#!/usr/bin/env python3
"""
macOS Tkinter Entry光标修复模块
"""

import tkinter as tk
from tkinter import ttk
import platform

def create_macos_entry(parent, **kwargs):
    """
    创建适用于macOS的Entry输入框，修复光标显示问题
    
    Args:
        parent: 父容器
        **kwargs: 其他参数
        
    Returns:
        tk.Entry: 配置好的Entry组件
    """
    # macOS特定的默认配置
    macos_defaults = {
        'insertwidth': 2,  # 光标宽度
        'insertbackground': 'black',  # 光标颜色
        'highlightthickness': 1,  # 高亮边框厚度
        'highlightcolor': '#007AFF',  # macOS蓝色
        'highlightbackground': '#CCCCCC',  # 默认边框色
        'relief': 'flat',  # 平面样式
        'bd': 1,  # 边框宽度
        'bg': 'white',  # 背景色
        'fg': 'black',  # 前景色
        'selectbackground': '#007AFF',  # 选择背景色
        'selectforeground': 'white',  # 选择前景色
        'insertofftime': 300,  # 光标闪烁关闭时间
        'insertontime': 600,  # 光标闪烁开启时间
    }
    
    # 合并用户参数和macOS默认参数
    final_kwargs = macos_defaults.copy()
    final_kwargs.update(kwargs)
    
    # 创建Entry
    entry = tk.Entry(parent, **final_kwargs)
    
    # 添加macOS特定的绑定
    def on_entry_click(event):
        """处理点击事件，确保光标正常显示"""
        widget = event.widget
        widget.focus_set()
        # 设置光标到文本末尾
        if hasattr(widget, 'icursor'):
            current_text = widget.get()
            widget.icursor(len(current_text))
        # 阻止事件冒泡，避免焦点问题
        return "break"
    
    def on_focus_in(event):
        """获得焦点时的样式"""
        widget = event.widget
        widget.config(
            highlightbackground='#007AFF',
            highlightcolor='#007AFF'
        )
    
    def on_focus_out(event):
        """失去焦点时的样式"""
        widget = event.widget
        widget.config(
            highlightbackground='#CCCCCC',
            highlightcolor='#CCCCCC'
        )
    
    # 绑定事件
    entry.bind("<Button-1>", on_entry_click)
    entry.bind("<FocusIn>", on_focus_in)
    entry.bind("<FocusOut>", on_focus_out)
    
    return entry

def apply_macos_entry_style(entry_widget):
    """
    为现有的Entry组件应用macOS样式修复
    
    Args:
        entry_widget: tk.Entry或ttk.Entry组件
    """
    if isinstance(entry_widget, tk.Entry):
        # 已经是tk.Entry，直接应用样式
        entry_widget.config(
            insertwidth=2,
            insertbackground='black',
            highlightthickness=1,
            highlightcolor='#007AFF',
            highlightbackground='#CCCCCC',
            insertofftime=300,
            insertontime=600
        )
    elif isinstance(entry_widget, ttk.Entry):
        # 如果是ttk.Entry，建议替换为tk.Entry或应用样式
        # 这里我们创建一个包装器来提供类似功能
        pass

def fix_dialog_focus(dialog, first_entry):
    """
    修复对话框的焦点问题
    
    Args:
        dialog: 对话框窗口
        first_entry: 第一个输入框
    """
    # 确保对话框在macOS上正确处理焦点
    dialog.update_idletasks()
    
    # 延迟设置焦点，确保对话框完全显示
    dialog.after(100, lambda: first_entry.focus_set())
    
    # 确保对话框是模态的
    dialog.grab_set()
    dialog.transient(dialog.master)
    
    # 居中显示
    center_dialog(dialog)

def center_dialog(dialog):
    """居中显示对话框"""
    dialog.update_idletasks()
    width = dialog.winfo_width()
    height = dialog.winfo_height()
    x = (dialog.winfo_screenwidth() // 2) - (width // 2)
    y = (dialog.winfo_screenheight() // 2) - (height // 2)
    dialog.geometry(f'+{x}+{y}')

# 测试函数
def test_macos_entry():
    """测试macOS Entry修复"""
    root = tk.Tk()
    root.title("macOS Entry光标测试")
    root.geometry("400x300")
    
    frame = ttk.Frame(root, padding="20")
    frame.pack(fill=tk.BOTH, expand=True)
    
    # 使用修复的Entry
    ttk.Label(frame, text="修复的Entry:").grid(row=0, column=0, sticky=tk.W, pady=10)
    fixed_entry = create_macos_entry(frame, width=30)
    fixed_entry.grid(row=0, column=1, padx=10, pady=10)
    
    # 普通ttk.Entry对比
    ttk.Label(frame, text="普通ttk.Entry:").grid(row=1, column=0, sticky=tk.W, pady=10)
    normal_entry = ttk.Entry(frame, width=30)
    normal_entry.grid(row=1, column=1, padx=10, pady=10)
    
    # 信息标签
    info = ttk.Label(frame, text="点击输入框测试光标显示", foreground="blue")
    info.grid(row=2, column=0, columnspan=2, pady=20)
    
    def check_focus():
        focused = root.focus_get()
        if focused:
            info.config(text=f"焦点: {focused.winfo_class()} (ID: {focused.winfo_id()})")
        root.after(1000, check_focus)
    
    # 设置初始焦点
    fixed_entry.focus_set()
    check_focus()
    
    root.mainloop()

if __name__ == "__main__" and platform.system() == "Darwin":
    print("在macOS上测试Entry光标修复...")
    test_macos_entry()