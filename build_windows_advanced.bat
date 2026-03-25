@echo off
echo ========================================
echo OTPAuth Windows可执行程序构建脚本
echo ========================================

REM 设置编码为UTF-8
chcp 65001 >nul 2>&1

REM 检查是否在Windows系统上
ver >nul 2>&1
if %errorlevel% neq 0 (
    echo 错误: 此脚本只能在Windows系统上运行
    pause
    exit /b 1
)

REM 检查Python
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo 错误: 未找到Python，请确保Python已安装并添加到PATH
    echo.
    echo 请访问 https://www.python.org/downloads/ 下载Python
    pause
    exit /b 1
)

echo Python版本:
python --version
echo.

REM 检查pip
python -m pip --version >nul 2>&1
if %errorlevel% neq 0 (
    echo 错误: 未找到pip，请确保pip已安装
    pause
    exit /b 1
)

REM 升级pip
echo 正在升级pip...
python -m pip install --upgrade pip

REM 安装/升级PyInstaller
echo.
echo 正在安装PyInstaller...
python -m pip install --upgrade pyinstaller

REM 检查PyInstaller
python -c "import PyInstaller" >nul 2>&1
if %errorlevel% neq 0 (
    echo 错误: PyInstaller安装失败
    pause
    exit /b 1
)

echo.
echo PyInstaller版本:
python -c "import PyInstaller; print(PyInstaller.__version__)"

REM 检查项目结构
echo.
echo 检查项目结构...
if not exist "src\otpauth\main.py" (
    echo 错误: 未找到 src\otpauth\main.py
    echo 请确保在项目根目录运行此脚本
    pause
    exit /b 1
)

if not exist "src\otpauth\assets\logo.ico" (
    echo 警告: 未找到logo.ico图标文件，将使用默认图标
    echo 您可以创建logo.ico文件来获得更好的用户体验
)

REM 清理旧的构建文件
echo.
echo 清理旧的构建文件...
if exist "build" (
    echo 删除旧的build文件夹...
    rmdir /s /q build
)
if exist "dist" (
    echo 删除旧的dist文件夹...
    rmdir /s /q dist
)
if exist "__pycache__" (
    echo 删除__pycache__文件夹...
    rmdir /s /q __pycache__
)

REM 查找并删除所有__pycache__文件夹
for /d /r . %%d in (__pycache__) do (
    if exist "%%d" (
        echo 删除 %%d
        rmdir /s /q "%%d"
    )
)

REM 删除所有.pyc文件
echo 删除.pyc文件...
del /s /q *.pyc >nul 2>&1

REM 构建选项选择
echo.
echo ========================================
echo 选择构建模式:
echo 1. 单文件模式（推荐）- 生成一个独立的exe文件
echo 2. 多文件模式 - 生成多个文件，启动更快
echo ========================================
set /p build_mode=请输入选项 (1或2，默认1):

if "%build_mode%"=="" set build_mode=1
if "%build_mode%"=="2" (
    echo 选择多文件模式
    set spec_file=build_windows_folder.spec
) else (
    echo 选择单文件模式
    set spec_file=build_windows.spec
)

REM 创建对应的spec文件
echo.
echo 创建构建配置文件...
if "%build_mode%"=="2" (
    call :create_folder_spec
) else (
    if not exist "%spec_file%" (
        call :create_single_spec
    )
)

REM 开始构建
echo.
echo ========================================
echo 开始构建OTPAuth可执行程序...
echo 这可能需要几分钟时间，请耐心等待...
echo ========================================
echo.

python -m PyInstaller %spec_file% --clean --noconfirm

if %errorlevel% equ 0 (
    echo.
    echo ========================================
    echo 构建成功！ 🎉
    echo ========================================
    echo.
    
    if "%build_mode%"=="2" (
        echo 可执行文件位置: dist\OTPAuth\OTPAuth.exe
        echo 这是一个文件夹模式的应用，包含多个文件
    ) else (
        echo 可执行文件位置: dist\OTPAuth.exe
        echo 这是一个单文件应用，所有内容都打包在一个exe中
    )
    
    echo.
    echo 使用说明:
    echo 1. 双击 OTPAuth.exe 运行应用
    echo 2. 首次运行可能会显示Windows安全警告，选择"运行"
    echo 3. 应用界面将显示OTP认证器主窗口
    echo.
    echo 故障排除:
    echo - 如果无法运行，请检查Windows Defender是否阻止了程序
    echo - 确保有管理员权限（某些系统可能需要）
    echo - 查看dist文件夹中的README_WINDOWS.txt获取详细信息
    
    REM 创建分发信息文件
    call :create_readme
    
    echo.
    echo 是否现在运行测试？(y/n)
    set /p run_test=
    if /i "%run_test%"=="y" (
        if "%build_mode%"=="2" (
            start "" "dist\OTPAuth\OTPAuth.exe"
        ) else (
            start "" "dist\OTPAuth.exe"
        )
    )
    
) else (
    echo.
    echo ========================================
    echo 构建失败！ 😞
    echo ========================================
    echo.
    echo 常见解决方案:
    echo 1. 确保所有Python依赖都已安装
    echo 2. 检查磁盘空间是否充足
    echo 3. 尝试重新安装PyInstaller: pip install --force-reinstall pyinstaller
    echo 4. 查看上面的错误信息，搜索具体错误解决方案
    echo.
    echo 错误日志已保存到: build_error.log
    echo %date% %time%: 构建失败，错误代码 %errorlevel% >> build_error.log
)

echo.
echo 按任意键退出...
pause >nul
exit /b

:create_single_spec
echo 创建单文件spec配置...
(
echo # -*- mode: python ; coding: utf-8 -*-
echo.
echo import sys
echo import os
echo from pathlib import Path
echo.
echo # 获取项目根目录
echo project_root = Path(SPECPATH).parent
echo.
echo app_name = "OTPAuth"
echo.
echo # 添加src到Python路径
echo sys.path.insert(0, str(project_root / "src"))
echo.
echo block_cipher = None
echo.
echo # 数据文件
echo added_files = [
echo     (str(project_root / "src" / "otpauth" / "assets" / "logo.png"), "otpauth/assets"),echo     (str(project_root / "src" / "otpauth" / "assets" / "logo.ico"), "otpauth/assets"),echo     (str(project_root / "README.md"), "."),echo     (str(project_root / "LICENSE"), "."),echo ]
echo.
echo # 隐藏导入
echo hiddenimports = [
echo     "otpauth.core.otp",echo     "otpauth.core.storage", 
echo     "otpauth.ui.main_window",echo     "otpauth.utils.constants",echo     "tkinter",echo     "tkinter.ttk",echo     "threading",echo     "time",echo     "json",echo     "uuid",echo     "datetime",echo     "base64",echo     "hmac",echo     "hashlib",echo     "struct",echo     "pathlib",echo     "platform",echo ]
echo.
echo a = Analysis(^necho     [str(project_root / "src" / "otpauth" / "main.py")],^necho     pathex=[str(project_root / "src")],^necho     binaries=[],^necho     datas=added_files,^necho     hiddenimports=hiddenimports,^necho     hookspath=[],^necho     hooksconfig={},^necho     runtime_hooks=[],^necho     excludes=[],^necho     win_no_prefer_redirects=False,^necho     win_private_assemblies=False,^necho     cipher=block_cipher,^necho     noarchive=False,^necho )^necho.
echo pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)^necho.
echo exe = EXE(^necho     pyz,^necho     a.scripts,^necho     a.binaries,^necho     a.zipfiles,^necho     a.datas,^necho     [],^necho     name=app_name,^necho     debug=False,^necho     bootloader_ignore_signals=False,^necho     strip=False,^necho     upx=True,^necho     upx_exclude=[],^necho     runtime_tmpdir=None,^necho     console=False,^necho     disable_windowed_traceback=False,^necho     argv_emulation=False,^necho     target_arch=None,^necho     codesign_identity=None,^necho     entitlements_file=None,^necho     icon=str(project_root / "src" / "otpauth" / "assets" / "logo.ico") if os.path.exists(str(project_root / "src" / "otpauth" / "assets" / "logo.ico")) else None,^necho )^necho.
echo coll = COLLECT(^necho     exe,^necho     a.binaries,^necho     a.zipfiles,^necho     a.datas,^necho     strip=False,^necho     upx=True,^necho     upx_exclude=[],^necho     name=app_name,^necho )
) > build_windows.spec
exit /b

:create_folder_spec
echo 创建多文件spec配置...
(
echo # -*- mode: python ; coding: utf-8 -*-
echo.
echo import sys
echo import os
echo from pathlib import Path
echo.
echo # 获取项目根目录
echo project_root = Path(SPECPATH).parent
echo.
echo app_name = "OTPAuth"
echo.
echo # 添加src到Python路径
echo sys.path.insert(0, str(project_root / "src"))
echo.
echo block_cipher = None
echo.
echo # 数据文件
echo added_files = [
echo     (str(project_root / "src" / "otpauth" / "assets" / "logo.png"), "otpauth/assets"),echo     (str(project_root / "src" / "otpauth" / "assets" / "logo.ico"), "otpauth/assets"),echo     (str(project_root / "README.md"), "."),echo     (str(project_root / "LICENSE"), "."),echo ]
echo.
echo # 隐藏导入
echo hiddenimports = [
echo     "otpauth.core.otp",echo     "otpauth.core.storage", 
echo     "otpauth.ui.main_window",echo     "otpauth.utils.constants",echo     "tkinter",echo     "tkinter.ttk",echo     "threading",echo     "time",echo     "json",echo     "uuid",echo     "datetime",echo     "base64",echo     "hmac",echo     "hashlib",echo     "struct",echo     "pathlib",echo     "platform",echo ]
echo.
echo a = Analysis(^necho     [str(project_root / "src" / "otpauth" / "main.py")],^necho     pathex=[str(project_root / "src")],^necho     binaries=[],^necho     datas=added_files,^necho     hiddenimports=hiddenimports,^necho     hookspath=[],^necho     hooksconfig={},^necho     runtime_hooks=[],^necho     excludes=[],^necho     win_no_prefer_redirects=False,^necho     win_private_assemblies=False,^necho     cipher=block_cipher,^necho     noarchive=False,^necho )^necho.
echo pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)^necho.
echo exe = EXE(^necho     pyz,^necho     a.scripts,^necho     [],^necho     exclude_binaries=True,^necho     name=app_name,^necho     debug=False,^necho     bootloader_ignore_signals=False,^necho     strip=False,^necho     upx=True,^necho     console=False,^necho     disable_windowed_traceback=False,^necho     argv_emulation=False,^necho     target_arch=None,^necho     codesign_identity=None,^necho     entitlements_file=None,^necho     icon=str(project_root / "src" / "otpauth" / "assets" / "logo.ico") if os.path.exists(str(project_root / "src" / "otpauth" / "assets" / "logo.ico")) else None,^necho )^necho.
echo coll = COLLECT(^necho     exe,^necho     a.binaries,^necho     a.zipfiles,^necho     a.datas,^necho     strip=False,^necho     upx=True,^necho     upx_exclude=[],^necho     name=app_name,^necho )
) > build_windows_folder.spec
exit /b

:create_readme
echo 创建使用说明文件...
(
echo OTPAuth Windows可执行程序
echo =======================
echo.
echo 版本: 0.1.0
echo 构建日期: %date% %time%
echo.
echo 文件说明:
echo - OTPAuth.exe: 主应用程序
echo - 其他文件: 依赖库和资源文件
echo.
echo 使用方法:
echo 1. 双击 OTPAuth.exe 运行应用
echo 2. 首次运行可能会显示Windows安全警告，选择"运行"
echo 3. 应用界面将显示OTP认证器主窗口
echo.
echo 系统要求:
echo - Windows 7 或更高版本
echo - .NET Framework 4.5 或更高版本
echo.
echo 注意事项:
echo - 建议将整个文件夹复制到合适的位置（如C:\Program Files）
echo - 不要删除dist文件夹中的任何文件
echo - 可以创建OTPAuth.exe的桌面快捷方式
echo.
echo 故障排除:
echo - 如果无法运行，请检查Windows Defender是否阻止了程序
echo - 确保有管理员权限（某些系统可能需要）
echo - 查看README_WINDOWS.txt获取详细信息
) > dist\README_WINDOWS.txt
exit /b