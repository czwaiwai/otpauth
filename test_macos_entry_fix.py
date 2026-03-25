#!/usr/bin/env python3
"""
测试macOS Entry光标修复效果
"""

import sys
import os

# 添加 src 目录到 Python 路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

import tkinter as tk
from tkinter import ttk
import platform

# 从修复后的代码中导入
from otpauth.ui.main_window import create_macos_entry

def test_fixed_entry():
    """测试修复后的Entry组件"""
    
    print(f"操作系统: {platform.system()}")
    print(f"Python版本: {platform.python_version()}")
    print("=" * 60)
    print("测试修复后的Entry组件...")
    print("1. 点击输入框测试光标是否正常显示")
    print("2. 使用Tab键切换焦点")
    print("3. 观察光标颜色和闪烁")
    print("=" * 60)
    
    root = tk.Tk()
    root.title("macOS Entry光标修复测试")
    root.geometry("500x400")
    
    # 主框架
    main_frame = ttk.Frame(root, padding="20")
    main_frame.pack(fill=tk.BOTH, expand=True)
    
    # 标题
    title_label = ttk.Label(main_frame, text="macOS Entry光标修复测试", 
                           font=("Helvetica", 16, "bold"))
    title_label.grid(row=0, column=0, columnspan=2, pady=(0, 20))
    
    # 测试修复的Entry
    ttk.Label(main_frame, text="修复的Entry (发行方):").grid(row=1, column=0, sticky=tk.W, pady=10)
    issuer_entry = create_macos_entry(main_frame, width=30)
    issuer_entry.grid(row=1, column=1, padx=10, pady=10)
    issuer_entry.insert(0, "测试发行方")
    
    ttk.Label(main_frame, text="修复的Entry (账户名):").grid(row=2, column=0, sticky=tk.W, pady=10)
    name_entry = create_macos_entry(main_frame, width=30)
    name_entry.grid(row=2, column=1, padx=10, pady=10)
    name_entry.insert(0, "测试账户名")
    
    ttk.Label(main_frame, text="修复的Entry (密钥):").grid(row=3, column=0, sticky=tk.W, pady=10)
    secret_entry = create_macos_entry(main_frame, width=30)
    secret_entry.grid(row=3, column=1, padx=10, pady=10)
    secret_entry.insert(0, "JBSWY3DPEHPK3PXP")
    
    # 对比 - 普通ttk.Entry
    ttk.Label(main_frame, text="普通ttk.Entry (对比):").grid(row=4, column=0, sticky=tk.W, pady=10)
    normal_entry = ttk.Entry(main_frame, width=30)
    normal_entry.grid(row=4, column=1, padx=10, pady=10)
    normal_entry.insert(0, "普通输入框")
    
    # 状态显示
    status_frame = ttk.LabelFrame(main_frame, text="状态信息", padding="10")
    status_frame.grid(row=5, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=20)
    
    status_text = tk.Text(status_frame, height=6, width=50, wrap=tk.WORD)
    status_text.pack(fill=tk.BOTH, expand=True)
    
    def log_status(message):
        status_text.config(state=tk.NORMAL)
        status_text.insert(tk.END, message + "\n")
        status_text.see(tk.END)
        status_text.config(state=tk.DISABLED)
    
    def on_entry_click(event):
        """输入框点击事件"""
        widget = event.widget
        widget.focus_set()
        log_status(f"点击了Entry: {widget.winfo_class()} (ID: {widget.winfo_id()})")
        
        # 检查光标
        try:
            if hasattr(widget, 'icursor'):
                current_text = widget.get()
                widget.icursor(len(current_text))
                log_status(f"  - 光标位置已设置到: {len(current_text)}")
            
            if hasattr(widget, 'index'):
                cursor_pos = widget.index(tk.INSERT)
                log_status(f"  - 当前光标位置: {cursor_pos}")
                
        except Exception as e:
            log_status(f"  - 光标设置失败: {e}")
    
    def check_focus():
        """定期检查焦点"""
        focused = root.focus_get()
        if focused:
            focus_info = f"当前焦点: {focused.winfo_class()} (ID: {focused.winfo_id()})"
            # 只在变化时更新
            if not hasattr(check_focus, 'last_focus') or check_focus.last_focus != focus_info:
                log_status(focus_info)
                check_focus.last_focus = focus_info
        root.after(1000, check_focus)
    
    # 为所有输入框绑定点击事件
    for entry in [issuer_entry, name_entry, secret_entry, normal_entry]:
        entry.bind("<Button-1>", on_entry_click)
    
    # 添加操作按钮
    button_frame = ttk.Frame(main_frame)
    button_frame.grid(row=6, column=0, columnspan=2, pady=10)
    
    def clear_status():
        status_text.config(state=tk.NORMAL)
        status_text.delete(1.0, tk.END)
        status_text.config(state=tk.DISABLED)
    
    def test_tab_order():
        """测试Tab键顺序"""
        log_status("测试Tab键顺序...")
        issuer_entry.focus_set()
        log_status("  - 焦点已设置到第一个输入框")
    
    ttk.Button(button_frame, text="清空状态", command=clear_status).pack(side=tk.LEFT, padx=5)
    ttk.Button(button_frame, text="测试Tab顺序", command=test_tab_order).pack(side=tk.LEFT, padx=5)
    ttk.Button(button_frame, text="退出", command=root.quit).pack(side=tk.LEFT, padx=5)
    
    # 初始信息
    log_status("测试窗口已创建")
    log_status("请进行以下测试:")
    log_status("1. 点击不同的输入框")
    log_status("2. 观察光标是否正常显示")
    log_status("3. 使用Tab键切换焦点")
    log_status("4. 对比修复后的Entry和普通Entry")
    
    # 设置初始焦点
    issuer_entry.focus_set()
    log_status("初始焦点已设置到第一个修复的Entry")
    
    # 开始焦点检查
    check_focus()
    
    root.mainloop()

if __name__ == "__main__":
    test_fixed_entry()