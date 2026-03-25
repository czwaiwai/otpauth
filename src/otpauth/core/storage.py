"""
数据存储模块
"""

import json
import os
import time
from pathlib import Path
from typing import List, Dict, Optional


class AccountStorage:
    """账户数据存储"""

    def __init__(self, storage_path: Optional[str] = None):
        """
        初始化存储

        Args:
            storage_path: 存储文件路径，默认为 ~/.otpauth/accounts.json
        """
        if storage_path is None:
            home_dir = Path.home()
            storage_dir = home_dir / ".otpauth"
            storage_dir.mkdir(exist_ok=True)
            storage_path = str(storage_dir / "accounts.json")

        self.storage_path = storage_path
        self._ensure_storage_file()

    def _ensure_storage_file(self):
        """确保存储文件存在"""
        if not os.path.exists(self.storage_path):
            self._save_accounts([])

    def _load_accounts(self) -> List[Dict]:
        """
        从文件加载账户数据

        Returns:
            账户列表
        """
        try:
            with open(self.storage_path, "r", encoding="utf-8") as f:
                return json.load(f)
        except (json.JSONDecodeError, FileNotFoundError):
            return []

    def _save_accounts(self, accounts: List[Dict]):
        """
        保存账户数据到文件

        Args:
            accounts: 账户列表
        """
        with open(self.storage_path, "w", encoding="utf-8") as f:
            json.dump(accounts, f, indent=2, ensure_ascii=False)

    def add_account(
        self,
        name: str,
        issuer: str,
        secret: str,
        account_id: Optional[str] = None
    ) -> str:
        """
        添加账户

        Args:
            name: 账户名
            issuer: 发行方
            secret: 密钥
            account_id: 账户 ID（可选，自动生成）

        Returns:
            账户 ID
        """
        accounts = self._load_accounts()

        if account_id is None:
            account_id = self._generate_account_id()

        account = {
            "id": account_id,
            "name": name,
            "issuer": issuer,
            "secret": secret,
            "created_at": int(time.time())
        }

        accounts.append(account)
        self._save_accounts(accounts)

        return account_id

    def get_account(self, account_id: str) -> Optional[Dict]:
        """
        获取账户信息

        Args:
            account_id: 账户 ID

        Returns:
            账户信息字典，如果不存在则返回 None
        """
        accounts = self._load_accounts()
        return next((a for a in accounts if a["id"] == account_id), None)

    def get_all_accounts(self) -> List[Dict]:
        """
        获取所有账户

        Returns:
            账户列表
        """
        return self._load_accounts()

    def update_account(
        self,
        account_id: str,
        name: Optional[str] = None,
        issuer: Optional[str] = None,
        secret: Optional[str] = None
    ) -> bool:
        """
        更新账户信息

        Args:
            account_id: 账户 ID
            name: 新的账户名（可选）
            issuer: 新的发行方（可选）
            secret: 新的密钥（可选）

        Returns:
            是否更新成功
        """
        accounts = self._load_accounts()

        for account in accounts:
            if account["id"] == account_id:
                if name is not None:
                    account["name"] = name
                if issuer is not None:
                    account["issuer"] = issuer
                if secret is not None:
                    account["secret"] = secret

                self._save_accounts(accounts)
                return True

        return False

    def delete_account(self, account_id: str) -> bool:
        """
        删除账户

        Args:
            account_id: 账户 ID

        Returns:
            是否删除成功
        """
        accounts = self._load_accounts()
        original_length = len(accounts)

        accounts = [a for a in accounts if a["id"] != account_id]

        if len(accounts) < original_length:
            self._save_accounts(accounts)
            return True

        return False

    @staticmethod
    def _generate_account_id() -> str:
        """
        生成唯一的账户 ID

        Returns:
            账户 ID
        """
        import uuid
        return str(uuid.uuid4())

