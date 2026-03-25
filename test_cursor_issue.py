#!/usr/bin/env python3
"""
测试macOS上tkinter Entry光标问题的脚本
"""

import tkinter as tk
from tkinter import ttk
import platform

def test_entry_cursor():
    """测试Entry输入框光标问题"""
    
    print(f"操作系统: {platform.system()}")
    print(f"Python版本: {platform.python_version()}")
    print("=" * 50)
    
    # 创建主窗口
    root = tk.Tk()
    root.title("Entry光标测试")
    root.geometry("400x300")
    
    # 创建框架
    frame = ttk.Frame(root, padding="20")
    frame.pack(fill=tk.BOTH, expand=True)
    
    # 测试1: 普通Entry
    ttk.Label(frame, text="测试1 - 普通Entry:").grid(row=0, column=0, sticky=tk.W, pady=10)
    entry1 = ttk.Entry(frame, width=30)
    entry1.grid(row=0, column=1, padx=10, pady=10)
    
    # 测试2: 带焦点的Entry
    ttk.Label(frame, text="测试2 - 带焦点Entry:").grid(row=1, column=0, sticky=tk.W, pady=10)
    entry2 = ttk.Entry(frame, width=30)
    entry2.grid(row=1, column=1, padx=10, pady=10)
    
    # 测试3: 设置insertwidth的Entry
    ttk.Label(frame, text="测试3 - 自定义光标:").grid(row=2, column=0, sticky=tk.W, pady=10)
    entry3 = ttk.Entry(frame, width=30)
    entry3.grid(row=2, column=1, padx=10, pady=10)
    
    # 测试4: 设置insertontime的Entry
    ttk.Label(frame, text="测试4 - 闪烁光标:").grid(row=3, column=0, sticky=tk.W, pady=10)
    entry4 = tk.Entry(frame, width=30, insertwidth=2, insertontime=500, insertofftime=300)
    entry4.grid(row=3, column=1, padx=10, pady=10)
    
    # 信息标签
    info_label = ttk.Label(frame, text="点击输入框测试光标显示", foreground="blue")
    info_label.grid(row=4, column=0, columnspan=2, pady=20)
    
    def check_focus():
        """检查当前焦点"""
        focused = root.focus_get()
        if focused:
            info_label.config(text=f"当前焦点: {focused.winfo_class()} (ID: {focused.winfo_id()})")
        else:
            info_label.config(text="当前无焦点")
        root.after(1000, check_focus)
    
    def on_entry_click(event):
        """Entry点击事件"""
        widget = event.widget
        print(f"点击了Entry: {widget.winfo_id()}")
        print(f"Entry类名: {widget.winfo_class()}")
        print(f"Entry状态: {widget['state'] if hasattr(widget, 'state') else 'N/A'}")
        
        # 尝试强制设置焦点和光标
        widget.focus_set()
        if hasattr(widget, 'icursor'):
            widget.icursor(tk.END)
        
        # 检查是否有光标
        try:
            cursor_pos = widget.index(tk.INSERT)
            print(f"光标位置: {cursor_pos}")
        except Exception as e:
            print(f"获取光标位置失败: {e}")
    
    # 绑定点击事件
    for entry in [entry1, entry2, entry3, entry4]:
        entry.bind("<Button-1>", on_entry_click)
    
    # 设置初始焦点
    entry1.focus_set()
    
    # 开始焦点检查
    check_focus()
    
    # 添加说明文本
    instructions = tk.Text(frame, height=4, width=50, wrap=tk.WORD)
    instructions.grid(row=5, column=0, columnspan=2, pady=10)
    instructions.insert(tk.END, "说明:\n1. 点击不同的输入框\n2. 观察是否有光标出现\n3. 如果无光标，尝试使用Tab键切换\n4. 检查系统偏好设置中的光标设置")
    instructions.config(state=tk.DISABLED)
    
    print("测试窗口已创建，请进行测试...")
    print("观察点击输入框时光标是否正常显示")
    
    root.mainloop()

if __name__ == "__main__":
    test_entry_cursor()