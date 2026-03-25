"""
主窗口模块
"""

import tkinter as tk
from tkinter import ttk, messagebox
from typing import Dict, List
import threading
import time
import platform

from otpauth.core.otp import OTPGenerator
from otpauth.core.storage import AccountStorage

# macOS特定的Entry修复
def create_macos_entry(parent, **kwargs):
    """创建适用于macOS的Entry，修复光标问题"""
    if platform.system() == "Darwin":
        # macOS特定配置
        macos_config = {
            'insertwidth': 2,
            'insertbackground': 'black',
            'highlightthickness': 1,
            'highlightcolor': '#007AFF',
            'highlightbackground': '#CCCCCC',
            'insertofftime': 300,
            'insertontime': 600,
            'relief': 'flat',
            'bd': 1,
            'bg': 'white',
            'fg': 'black',
            'selectbackground': '#007AFF',
            'selectforeground': 'white'
        }
        # 合并用户配置
        macos_config.update(kwargs)
        return tk.Entry(parent, **macos_config)
    else:
        # 其他平台使用ttk.Entry
        return ttk.Entry(parent, **kwargs)


class MainWindow:
    """应用主窗口"""

    def __init__(self, root: tk.Tk):
        """
        初始化主窗口

        Args:
            root: Tkinter 根窗口
        """
        self.root = root
        self.root.title("OTP 认证器")
        self.root.geometry("400x320")
        self.root.minsize(400, 320)

        # 设置窗口居中
        self._center_window()

        # 设置窗口图标（如果有的话）
        # self.root.iconbitmap("assets/icons/app_icon.ico")

        self._setup_ui()

    def _center_window(self):
        """将窗口居中显示"""
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'{width}x{height}+{x}+{y}')

    def _setup_ui(self):
        """设置用户界面"""
        # 初始化存储和账户列表
        self.storage = AccountStorage()
        self.accounts: List[Dict] = self.storage.get_all_accounts()
        self.otp_generators: Dict[str, OTPGenerator] = {}
        self.otp_codes: Dict[str, str] = {}
        self.update_thread = None
        self.running = False

        # 创建菜单栏
        self._create_menu()

        # 创建主框架
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # 配置网格权重
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(0, weight=1)

        # 账户表格框架
        table_frame = ttk.Frame(main_frame)
        table_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        main_frame.rowconfigure(0, weight=1)

        # 创建表格
        self._create_account_table(table_frame)

        # 底部状态栏
        status_frame = ttk.Frame(main_frame)
        status_frame.grid(row=2, column=0, sticky=(tk.W, tk.E), pady=(10, 0))

        self.status_label = ttk.Label(
            status_frame,
            text="就绪",
            anchor=tk.W
        )
        self.status_label.pack(fill=tk.X)

        # 加载账户并启动更新
        self._load_accounts()
        self._start_otp_update()

    def _create_menu(self):
        """创建菜单栏"""
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)

        # 文件菜单
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="文件", menu=file_menu)
        file_menu.add_command(label="添加账户", command=self._on_add_account)
        file_menu.add_separator()
        file_menu.add_command(label="退出", command=self._on_exit)


        # 帮助菜单
        help_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="帮助", menu=help_menu)
        help_menu.add_command(label="关于", command=self._on_about)

    def _create_account_table(self, parent):
        """创建账户表格"""
        # 表格容器
        table_container = ttk.Frame(parent)
        table_container.pack(fill=tk.BOTH, expand=True)

        # 创建 Treeview
        columns = ("account", "otp_code", "countdown")
        self.tree = ttk.Treeview(
            table_container,
            columns=columns,
            show="headings",
            selectmode="browse",
            height=4
        )

        # 设置列标题
        self.tree.heading("account", text="账户名", anchor=tk.CENTER)
        self.tree.heading("otp_code", text="动态码", anchor=tk.CENTER)
        self.tree.heading("countdown", text="倒计时", anchor=tk.CENTER)

        # 设置列宽
        self.tree.column("account", width=140, anchor=tk.W)
        self.tree.column("otp_code", width=120, anchor=tk.CENTER)
        self.tree.column("countdown", width=60, anchor=tk.CENTER)

        # 设置字体大小和行高
        style = ttk.Style()
        style.theme_use("default")

        # 配置 Treeview 样式 - 添加边框
        style.configure("Treeview",
                    font=("Helvetica", 14),
                    rowheight=40,
                    borderwidth=1,
                    relief="solid",
                    background="white",
                    fieldbackground="white")

        # 配置表头样式 - 添加边框
        style.configure("Treeview.Heading",
                    font=("Helvetica", 13, "bold"),
                    borderwidth=1,
                    relief="solid",
                    padding=(10, 10),
                    background="#f0f0f0")

        # 配置单元格样式
        style.configure("Treeview.Cell",
                    borderwidth=1,
                    relief="solid")

        # 配置选中状态
        style.map("Treeview",
                 background=[('selected', '#e8f0fe')],
                 foreground=[('selected', 'black')])
        style.map("Treeview.Heading",
                 background=[('active', '#d0e0f0')])

        # 添加滚动条
        self.scrollbar = ttk.Scrollbar(
            table_container,
            orient=tk.VERTICAL,
            command=self.tree.yview
        )
        self.tree.configure(yscrollcommand=self.scrollbar.set)

        # 布局
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        self.scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        # 绑定单击事件（单击复制）
        self.tree.bind("<Button-1>", self._on_single_click)

        # 绑定右键事件（右键菜单）- 兼容 macOS 和 Windows/Linux
        self.tree.bind("<Button-3>", self._on_right_click)  # Windows/Linux
        self.tree.bind("<Button-2>", self._on_right_click)  # macOS

    def _load_accounts(self):
        """加载账户"""
        self.accounts = self.storage.get_all_accounts()
        self.otp_generators.clear()
        self.otp_codes.clear()

        for account in self.accounts:
            account_id = account["id"]
            secret = account["secret"]
            self.otp_generators[account_id] = OTPGenerator(secret)
            self.otp_codes[account_id] = "------"

        self._refresh_table()

    def _refresh_table(self):
        """刷新表格显示"""
        # 清空表格
        for item in self.tree.get_children():
            self.tree.delete(item)

        # 添加账户
        for account in self.accounts:
            account_id = account["id"]
            name = account["name"]
            issuer = account.get("issuer", "")
            display_name = f"{issuer} ({name})" if issuer else name
            otp_code = self.otp_codes.get(account_id, "------")

            # 获取倒计时
            generator = self.otp_generators.get(account_id)
            countdown = generator.get_time_remaining() if generator else 30

            self.tree.insert("", tk.END, values=(display_name, otp_code, f"{countdown}s"), tags=(account_id,))

        # 动态控制滚动条显示
        self._update_scrollbar_visibility()

    def _start_otp_update(self):
        """启动 OTP 更新线程"""
        self.running = True
        self.update_thread = threading.Thread(target=self._update_otp_codes, daemon=True)
        self.update_thread.start()

    def _update_otp_codes(self):
        """更新 OTP 码（在后台线程中运行）"""
        while self.running:
            try:
                # 更新所有 OTP 码
                for account_id, generator in self.otp_generators.items():
                    otp_code = generator.generate_totp()
                    self.otp_codes[account_id] = otp_code

                # 在主线程中更新 UI
                self.root.after(0, self._refresh_table)

                # 等待 1 秒
                time.sleep(1)
            except Exception as e:
                print(f"更新 OTP 码时出错: {e}")
                break

    def _on_add_account(self):
        """添加账户"""
        # 创建对话框
        dialog = tk.Toplevel(self.root)
        dialog.title("添加账户")
        dialog.geometry("400x260")
        dialog.transient(self.root)
        dialog.grab_set()

        # 居中显示
        dialog.update_idletasks()
        x = (dialog.winfo_screenwidth() // 2) - (dialog.winfo_width() // 2)
        y = (dialog.winfo_screenheight() // 2) - (dialog.winfo_height() // 2)
        dialog.geometry(f'+{x}+{y}')

        # 表单框架
        form_frame = ttk.Frame(dialog, padding="20")
        form_frame.pack(fill=tk.BOTH, expand=True)

        # 发行方
        ttk.Label(form_frame, text="发行方:").grid(row=0, column=0, sticky=tk.W, pady=5)
        issuer_entry = create_macos_entry(form_frame, width=30)
        issuer_entry.grid(row=0, column=1, pady=5, padx=(10, 0))

        # 账户名
        ttk.Label(form_frame, text="账户名:").grid(row=1, column=0, sticky=tk.W, pady=5)
        name_entry = create_macos_entry(form_frame, width=30)
        name_entry.grid(row=1, column=1, pady=5, padx=(10, 0))

        # 密钥
        ttk.Label(form_frame, text="密钥:").grid(row=2, column=0, sticky=tk.W, pady=5)
        secret_entry = create_macos_entry(form_frame, width=30)
        secret_entry.grid(row=2, column=1, pady=5, padx=(10, 0))

        # 提示信息
        hint_label = ttk.Label(
            form_frame,
            text="提示：请输入 Base32 编码的密钥",
            font=("Helvetica", 9),
            foreground="gray"
        )
        hint_label.grid(row=3, column=0, columnspan=2, pady=(5, 20))

        # 按钮框架
        button_frame = ttk.Frame(form_frame)
        button_frame.grid(row=4, column=0, columnspan=2, pady=10)

        def on_save():
            """保存账户"""
            issuer = issuer_entry.get().strip()
            name = name_entry.get().strip()
            secret = secret_entry.get().strip()

            if not name:
                messagebox.showerror("错误", "请输入账户名")
                return

            if not secret:
                messagebox.showerror("错误", "请输入密钥")
                return

            try:
                # 验证密钥格式
                from otpauth.core.otp import OTPGenerator
                test_generator = OTPGenerator(secret)
                test_generator._base32_decode(secret)
            except Exception as e:
                messagebox.showerror("错误", f"密钥格式错误: {e}")
                return

            # 保存账户
            try:
                account_id = self.storage.add_account(name, issuer, secret)
                self.status_label.config(text=f"账户 '{name}' 添加成功")
                self._load_accounts()
                dialog.destroy()
            except Exception as e:
                messagebox.showerror("错误", f"保存账户失败: {e}")

        def on_cancel():
            """取消"""
            dialog.destroy()

        def on_entry_click(event):
            """输入框点击事件 - 确保macOS上光标正常显示"""
            widget = event.widget
            widget.focus_set()
            # 设置光标到文本末尾
            if hasattr(widget, 'icursor'):
                current_text = widget.get()
                widget.icursor(len(current_text))
            return "break"  # 阻止事件冒泡

        def on_focus_in(event):
            """获得焦点时的样式"""
            if platform.system() == "Darwin":
                event.widget.config(highlightbackground='#007AFF', highlightcolor='#007AFF')

        def on_focus_out(event):
            """失去焦点时的样式"""
            if platform.system() == "Darwin":
                event.widget.config(highlightbackground='#CCCCCC', highlightcolor='#CCCCCC')

        # 为所有输入框绑定点击事件（仅macOS需要）
        if platform.system() == "Darwin":
            for entry in [issuer_entry, name_entry, secret_entry]:
                entry.bind("<Button-1>", on_entry_click)
                entry.bind("<FocusIn>", on_focus_in)
                entry.bind("<FocusOut>", on_focus_out)

        ttk.Button(button_frame, text="保存", command=on_save, width=10).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="取消", command=on_cancel, width=10).pack(side=tk.LEFT, padx=5)

        # 设置初始焦点到第一个输入框
        issuer_entry.focus_set()

    def _on_exit(self):
        """退出应用"""
        self.running = False
        self.root.quit()
        self.root.destroy()

    def _on_about(self):
        """关于"""
        about_text = """OTPAuth v0.1.0

一个基于 Tkinter 的 OTP 认证应用

功能特点：
• 支持 TOTP/HOTP 算法
• 安全的本地存储
• 简洁易用的界面

© 2026 OTPAuth"""
        messagebox.showinfo("关于", about_text)

    def _on_single_click(self, event):
        """单击事件 - 复制动态码"""
        # 获取点击的行
        item = self.tree.identify_row(event.y)
        if item:
            account_id = self.tree.item(item, "tags")[0]
            otp_code = self.otp_codes.get(account_id, "")
            if otp_code and otp_code != "------":
                self._copy_to_clipboard(otp_code)
                self.status_label.config(text=f"已复制: {otp_code}")

    def _on_right_click(self, event):
        """右键点击事件 - 显示上下文菜单"""
        # 获取点击的行
        item = self.tree.identify_row(event.y)
        if item:
            # 选中该行
            self.tree.selection_set(item)

            # 获取账户ID，避免闭包问题
            account_id = self.tree.item(item, "tags")[0] if self.tree.item(item, "tags") else None

            # 创建右键菜单
            context_menu = tk.Menu(self.root, tearoff=0)
            # 使用默认参数捕获 account_id 的值，而不是引用
            context_menu.add_command(label="删除账户", command=lambda aid=account_id: self._on_delete_account_from_context(aid))

            # 在鼠标位置显示菜单
            try:
                # macOS 可能需要使用 tk_popup
                context_menu.tk_popup(event.x_root, event.y_root)
            except Exception as e:
                # 如果 tk_popup 失败，尝试使用 post
                try:
                    context_menu.post(event.x_root, event.y_root)
                except Exception as e2:
                    print(f"显示右键菜单失败: {e2}")

    def _on_delete_account_from_context(self, account_id):
        """从右键菜单删除账户"""
        if not account_id:
            return

        account = next((a for a in self.accounts if a["id"] == account_id), None)

        if account:
            if messagebox.askyesno("确认", f"确定要删除账户 '{account['name']}' 吗？"):
                try:
                    self.storage.delete_account(account_id)
                    self.status_label.config(text=f"账户 '{account['name']}' 已删除")
                    self._load_accounts()
                except Exception as e:
                    messagebox.showerror("错误", f"删除账户失败: {e}")

    def _copy_to_clipboard(self, text: str):
        """复制到剪贴板"""
        self.root.clipboard_clear()
        self.root.clipboard_append(text)
        self.root.update()

    def _update_scrollbar_visibility(self):
        """动态控制滚动条显示"""
        # 获取表格中的项目数量
        item_count = len(self.tree.get_children())

        # 如果项目数量超过显示高度（4行），显示滚动条
        if item_count > 4:
            self.scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        else:
            self.scrollbar.pack_forget()

    def show(self):
        """显示窗口"""
        # 设置窗口关闭事件
        self.root.protocol("WM_DELETE_WINDOW", self._on_exit)
        self.root.mainloop()