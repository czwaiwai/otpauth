"""
账户存储测试
"""

import pytest
import tempfile
import os
from otpauth.core.storage import AccountStorage


class TestAccountStorage:
    """账户存储测试类"""

    @pytest.fixture
    def temp_storage(self):
        """创建临时存储"""
        with tempfile.NamedTemporaryFile(mode="w", delete=False, suffix=".json") as f:
            temp_path = f.name

        storage = AccountStorage(temp_path)
        yield storage

        # 清理
        if os.path.exists(temp_path):
            os.remove(temp_path)

    def test_add_account(self, temp_storage):
        """测试添加账户"""
        account_id = temp_storage.add_account(
            name="test@example.com",
            issuer="TestService",
            secret="JBSWY3DPEHPK3PXP"
        )

        assert account_id is not None
        assert isinstance(account_id, str)

    def test_get_account(self, temp_storage):
        """测试获取账户"""
        account_id = temp_storage.add_account(
            name="test@example.com",
            issuer="TestService",
            secret="JBSWY3DPEHPK3PXP"
        )

        account = temp_storage.get_account(account_id)

        assert account is not None
        assert account["name"] == "test@example.com"
        assert account["issuer"] == "TestService"
        assert account["secret"] == "JBSWY3DPEHPK3PXP"

    def test_get_all_accounts(self, temp_storage):
        """测试获取所有账户"""
        temp_storage.add_account("user1@example.com", "Service1", "SECRET1")
        temp_storage.add_account("user2@example.com", "Service2", "SECRET2")

        accounts = temp_storage.get_all_accounts()

        assert len(accounts) == 2

    def test_update_account(self, temp_storage):
        """测试更新账户"""
        account_id = temp_storage.add_account(
            name="old@example.com",
            issuer="OldService",
            secret="OLDSECRET"
        )

        success = temp_storage.update_account(
            account_id,
            name="new@example.com",
            issuer="NewService"
        )

        assert success is True

        account = temp_storage.get_account(account_id)
        assert account["name"] == "new@example.com"
        assert account["issuer"] == "NewService"

    def test_delete_account(self, temp_storage):
        """测试删除账户"""
        account_id = temp_storage.add_account(
            name="test@example.com",
            issuer="TestService",
            secret="JBSWY3DPEHPK3PXP"
        )

        success = temp_storage.delete_account(account_id)

        assert success is True

        account = temp_storage.get_account(account_id)
        assert account is None

