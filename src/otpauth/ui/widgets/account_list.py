"""
账户列表组件
"""

import tkinter as tk
from tkinter import ttk
from typing import List, Dict, Optional, Callable


class AccountList(ttk.Frame):
    """账户列表组件"""

    def __init__(self, parent: tk.Widget, **kwargs):
        """
        初始化账户列表组件

        Args:
            parent: 父组件
            **kwargs: 其他参数
        """
        super().__init__(parent, **kwargs)
        self.accounts: List[Dict] = []
        self._on_select_callback: Optional[Callable] = None
        self._on_delete_callback: Optional[Callable] = None

        self._setup_ui()

    def _setup_ui(self):
        """设置用户界面"""
        # 创建 Treeview
        columns = ("name", "issuer")
        self.tree = ttk.Treeview(
            self,
            columns=columns,
            show="headings",
            selectmode="browse"
        )

        # 设置列标题
        self.tree.heading("name", text="账户名")
        self.tree.heading("issuer", text="发行方")

        # 设置列宽
        self.tree.column("name", width=200)
        self.tree.column("issuer", width=150)

        # 添加滚动条
        scrollbar = ttk.Scrollbar(
            self,
            orient=tk.VERTICAL,
            command=self.tree.yview
        )
        self.tree.configure(yscrollcommand=scrollbar.set)

        # 布局
        self.tree.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))

        # 配置网格权重
        self.columnconfigure(0, weight=1)
        self.rowconfigure(0, weight=1)

        # 绑定选择事件
        self.tree.bind("<<TreeviewSelect>>", self._on_select)

    def add_account(self, name: str, issuer: str, account_id: str):
        """
        添加账户

        Args:
            name: 账户名
            issuer: 发行方
            account_id: 账户 ID
        """
        account = {
            "id": account_id,
            "name": name,
            "issuer": issuer
        }
        self.accounts.append(account)
        self.tree.insert("", tk.END, values=(name, issuer), tags=(account_id,))

    def remove_account(self, account_id: str):
        """
        删除账户

        Args:
            account_id: 账户 ID
        """
        # 从列表中删除
        self.accounts = [a for a in self.accounts if a["id"] != account_id]

        # 从 Treeview 中删除
        for item in self.tree.get_children():
            if self.tree.item(item, "tags")[0] == account_id:
                self.tree.delete(item)
                break

    def clear(self):
        """清空所有账户"""
        self.accounts.clear()
        for item in self.tree.get_children():
            self.tree.delete(item)

    def get_selected_account(self) -> Optional[Dict]:
        """
        获取选中的账户

        Returns:
            选中的账户字典，如果没有选中则返回 None
        """
        selection = self.tree.selection()
        if not selection:
            return None

        item = selection[0]
        account_id = self.tree.item(item, "tags")[0]
        return next((a for a in self.accounts if a["id"] == account_id), None)

    def set_select_callback(self, callback: Callable):
        """
        设置选择回调函数

        Args:
            callback: 回调函数
        """
        self._on_select_callback = callback

    def set_delete_callback(self, callback: Callable):
        """
        设置删除回调函数

        Args:
            callback: 回调函数
        """
        self._on_delete_callback = callback

    def _on_select(self, event):
        """选择事件回调"""
        if self._on_select_callback:
            account = self.get_selected_account()
            self._on_select_callback(account)

