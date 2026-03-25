"""
OTP 生成模块
"""

import hmac
import hashlib
import base64
import struct
import time


class OTPGenerator:
    """OTP (One-Time Password) 生成器"""

    def __init__(self, secret: str, digits: int = 6, algorithm: str = "sha1"):
        """
        初始化 OTP 生成器

        Args:
            secret: Base32 编码的密钥
            digits: OTP 码位数
            algorithm: 哈希算法 (sha1, sha256, sha512)
        """
        self.secret = secret
        self.digits = digits
        self.algorithm = algorithm.lower()

    def generate_totp(self, time_step: int = 30) -> str:
        """
        生成 TOTP (Time-based One-Time Password)

        Args:
            time_step: 时间步长（秒）

        Returns:
            TOTP 码
        """
        # 获取当前时间戳
        current_time = int(time.time())

        # 计算计数器
        counter = current_time // time_step

        return self._generate_hotp(counter)

    def _generate_hotp(self, counter: int) -> str:
        """
        生成 HOTP (HMAC-based One-Time Password)

        Args:
            counter: 计数器值

        Returns:
            HOTP 码
        """
        # 将密钥从 Base32 解码为字节
        key = self._base32_decode(self.secret)

        # 将计数器转换为 8 字节的大端序
        counter_bytes = struct.pack(">Q", counter)

        # 选择哈希算法
        hash_func = {
            "sha1": hashlib.sha1,
            "sha256": hashlib.sha256,
            "sha512": hashlib.sha512
        }.get(self.algorithm, hashlib.sha1)

        # 计算 HMAC
        hmac_result = hmac.new(key, counter_bytes, hash_func).digest()

        # 动态截取
        offset = hmac_result[-1] & 0x0F
        code = (
            (hmac_result[offset] & 0x7F) << 24 |
            (hmac_result[offset + 1] & 0xFF) << 16 |
            (hmac_result[offset + 2] & 0xFF) << 8 |
            (hmac_result[offset + 3] & 0xFF)
        )

        # 取模并格式化
        return str(code % (10 ** self.digits)).zfill(self.digits)

    @staticmethod
    def _base32_decode(secret: str) -> bytes:
        """
        Base32 解码

        Args:
            secret: Base32 编码的字符串

        Returns:
            解码后的字节
        """
        # 添加填充
        padding = 8 - (len(secret) % 8)
        if padding != 8:
            secret += "=" * padding

        return base64.b32decode(secret.upper())

    def get_time_remaining(self, time_step: int = 30) -> int:
        """
        获取当前 OTP 码剩余有效时间

        Args:
            time_step: 时间步长（秒）

        Returns:
            剩余秒数
        """
        current_time = int(time.time())
        return time_step - (current_time % time_step)

