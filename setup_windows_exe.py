#!/usr/bin/env python3
"""
Windows可执行程序打包配置脚本
使用PyInstaller将OTPAuth应用打包成Windows可执行文件
"""

import os
import sys
import platform
import subprocess
import shutil
from pathlib import Path

def check_environment():
    """检查打包环境"""
    print("=" * 60)
    print("OTPAuth Windows可执行程序打包工具")
    print("=" * 60)
    print(f"操作系统: {platform.system()}")
    print(f"Python版本: {sys.version}")
    print(f"工作目录: {os.getcwd()}")
    print("=" * 60)
    
    if platform.system() == "Windows":
        print("✓ 当前系统支持Windows打包")
    else:
        print("⚠  当前系统不是Windows，打包的可执行文件将用于Windows")
    
    # 检查PyInstaller
    try:
        import PyInstaller
        print(f"✓ PyInstaller已安装: {PyInstaller.__version__}")
    except ImportError:
        print("✗ PyInstaller未安装，正在安装...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "pyinstaller"])
        print("✓ PyInstaller安装完成")

def create_spec_file():
    """创建PyInstaller spec配置文件"""
    spec_content = '''# -*- mode: python ; coding: utf-8 -*-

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
'''
    
    spec_path = "build_windows.spec"
    with open(spec_path, "w", encoding="utf-8") as f:
        f.write(spec_content)
    
    print(f"✓ 创建spec文件: {spec_path}")
    return spec_path

def create_build_script():
    """创建Windows批处理构建脚本"""
    batch_content = '''@echo off
echo ========================================
echo OTPAuth Windows可执行程序构建脚本
echo ========================================

REM 检查Python
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo 错误: 未找到Python，请确保Python已安装并添加到PATH
    pause
    exit /b 1
)

REM 安装依赖
echo 安装依赖...
python -m pip install --upgrade pip
python -m pip install pyinstaller

REM 检查PyInstaller
python -c "import PyInstaller" >nul 2>&1
if %errorlevel% neq 0 (
    echo 错误: PyInstaller安装失败
    pause
    exit /b 1
)

REM 创建图标（如果不存在）
if not exist "src\\otpauth\\assets\\logo.ico" (
    echo 警告: 未找到logo.ico图标文件，将使用默认图标
    echo 您可以创建logo.ico文件来获得更好的用户体验
)

REM 构建可执行文件
echo 开始构建...
python -m PyInstaller build_windows.spec --clean

if %errorlevel% equ 0 (
    echo ========================================
    echo 构建成功！
    echo 可执行文件位置: dist\\OTPAuth.exe
    echo ========================================
    echo 您可以运行 dist\\OTPAuth.exe 来测试应用
) else (
    echo ========================================
    echo 构建失败！
    echo 请检查错误信息
    echo ========================================
)

pause
'''
    
    with open("build_windows.bat", "w", encoding="utf-8") as f:
        f.write(batch_content)
    
    print("✓ 创建Windows构建脚本: build_windows.bat")

def create_icon():
    """创建应用图标（如果不存在）"""
    icon_path = "src/otpauth/assets/logo.ico"
    
    if not os.path.exists(icon_path):
        print("⚠  未找到logo.ico图标文件")
        print("正在创建默认图标...")
        
        try:
            # 创建简单的ICO文件（使用Python生成）
            from PIL import Image, ImageDraw, ImageFont
            
            # 创建图像
            img = Image.new('RGBA', (64, 64), (255, 255, 255, 0))
            draw = ImageDraw.Draw(img)
            
            # 绘制圆形背景
            draw.ellipse([4, 4, 60, 60], fill=(0, 122, 255, 255))  # macOS蓝色
            
            # 绘制文字
            try:
                font = ImageFont.truetype("/System/Library/Fonts/Arial.ttf", 24)
            except:
                font = ImageFont.load_default()
            
            draw.text((20, 18), "OTP", fill=(255, 255, 255, 255), font=font)
            
            # 保存为ICO
            img.save(icon_path, 'ICO')
            print(f"✓ 创建图标: {icon_path}")
            
        except ImportError:
            print("✗ 需要PIL库来创建图标，请先安装: pip install Pillow")
            print("或使用现有的.ico文件")
            return False
        except Exception as e:
            print(f"✗ 创建图标失败: {e}")
            return False
    else:
        print(f"✓ 找到现有图标: {icon_path}")
    
    return True

def create_distribution_info():
    """创建分发信息文件"""
    info_content = f'''OTPAuth Windows可执行程序
========================

版本: 0.1.0
构建日期: {platform.python_version()}
Python版本: {platform.python_version()}

文件说明:
- OTPAuth.exe: 主应用程序
- 其他文件: 依赖库和资源文件

使用方法:
1. 双击 OTPAuth.exe 运行应用
2. 首次运行可能会显示Windows安全警告，选择"运行"
3. 应用界面将显示OTP认证器主窗口

系统要求:
- Windows 7 或更高版本
- .NET Framework 4.5 或更高版本

注意事项:
- 建议将整个文件夹复制到合适的位置（如C:\\Program Files）
- 不要删除dist文件夹中的任何文件
- 可以创建OTPAuth.exe的桌面快捷方式

故障排除:
- 如果无法运行，请检查Windows Defender是否阻止了程序
- 确保有管理员权限（某些系统可能需要）
'''
    
    with open("dist/README_WINDOWS.txt", "w", encoding="utf-8") as f:
        f.write(info_content)
    
    print("✓ 创建分发信息文件: dist/README_WINDOWS.txt")

def main():
    """主函数"""
    try:
        # 检查环境
        check_environment()
        
        # 创建图标
        create_icon()
        
        # 创建spec文件
        spec_file = create_spec_file()
        
        # 创建构建脚本
        create_build_script()
        
        print("\n" + "=" * 60)
        print("Windows打包配置完成！")
        print("=" * 60)
        print("下一步操作:")
        print("1. 在Windows系统上运行 build_windows.bat")
        print("2. 等待构建完成")
        print("3. 在dist文件夹中找到OTPAuth.exe")
        print("4. 运行OTPAuth.exe测试应用")
        print("=" * 60)
        
        # 如果在Windows上，提示可以直接运行
        if platform.system() == "Windows":
            print("\n✓ 您可以直接运行以下命令开始构建:")
            print("build_windows.bat")
            print("\n或者使用PyInstaller直接构建:")
            print(f"python -m PyInstaller {spec_file} --clean")
        else:
            print("\n⚠  您当前不在Windows系统上")
            print("生成的配置文件可以在Windows系统上使用")
            print("请将整个项目文件夹复制到Windows系统")
            print("然后运行 build_windows.bat")
        
    except Exception as e:
        print(f"✗ 配置过程中出现错误: {e}")
        return 1
    
    return 0

if __name__ == "__main__":
    sys.exit(main())