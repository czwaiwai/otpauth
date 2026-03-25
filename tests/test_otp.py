"""
OTP 生成器测试
"""

import pytest
from otpauth.core.otp import OTPGenerator


class TestOTPGenerator:
    """OTP 生成器测试类"""

    def test_generate_totp(self):
        """测试 TOTP 生成"""
        # 使用测试密钥（Google Authenticator 测试用例）
        secret = "JBSWY3DPEHPK3PXP"
        generator = OTPGenerator(secret)

        code = generator.generate_totp()

        # 验证返回的是 6 位数字
        assert len(code) == 6
        assert code.isdigit()

    def test_generate_totp_with_different_digits(self):
        """测试不同位数的 TOTP"""
        secret = "JBSWY3DPEHPK3PXP"
        generator = OTPGenerator(secret, digits=8)

        code = generator.generate_totp()

        assert len(code) == 8
        assert code.isdigit()

    def test_generate_totp_with_sha256(self):
        """测试使用 SHA256 算法"""
        secret = "JBSWY3DPEHPK3PXP"
        generator = OTPGenerator(secret, algorithm="sha256")

        code = generator.generate_totp()

        assert len(code) == 6
        assert code.isdigit()

    def test_get_time_remaining(self):
        """测试获取剩余时间"""
        secret = "JBSWY3DPEHPK3PXP"
        generator = OTPGenerator(secret)

        remaining = generator.get_time_remaining()

        assert 0 <= remaining <= 30

    def test_base32_decode(self):
        """测试 Base32 解码"""
        secret = "JBSWY3DPEHPK3PXP"
        generator = OTPGenerator(secret)

        decoded = generator._base32_decode(secret)

        assert isinstance(decoded, bytes)
        assert len(decoded) > 0

