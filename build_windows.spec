# -*- mode: python ; coding: utf-8 -*-

import sys
import os
from pathlib import Path

# 获取项目根目录
project_root = Path(SPECPATH).parent

# 应用信息
app_name = "OTPAuth"
app_version = "0.1.0"
app_description = "基于Tkinter的OTP认证应用"

# 添加src到Python路径
sys.path.insert(0, str(project_root / "src"))

block_cipher = None

# 数据文件
added_files = [
    # 应用图标
    (str(project_root / "src" / "otpauth" / "assets" / "logo.png"), "otpauth/assets"),
    # 其他资源文件
    (str(project_root / "README.md"), "."),
    (str(project_root / "LICENSE"), "."),
]

# 隐藏导入（自动检测不到的模块）
hiddenimports = [
    "otpauth.core.otp",
    "otpauth.core.storage", 
    "otpauth.ui.main_window",
    "otpauth.utils.constants",
    "tkinter",
    "tkinter.ttk",
    "threading",
    "time",
    "json",
    "uuid",
    "datetime",
    "base64",
    "hmac",
    "hashlib",
    "struct",
    "pathlib",
]

a = Analysis(
    [str(project_root / "src" / "otpauth" / "main.py")],
    pathex=[str(project_root / "src")],
    binaries=[],
    datas=added_files,
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

# Windows可执行文件配置
exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name=app_name,
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,  # 无控制台窗口（GUI应用）
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=str(project_root / "src" / "otpauth" / "assets" / "logo.ico") if os.path.exists(str(project_root / "src" / "otpauth" / "assets" / "logo.ico")) else None,
)

# 创建应用分发目录
coll = COLLECT(
    exe,
    a.binaries,
    a.zipfiles,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name=app_name,
)
