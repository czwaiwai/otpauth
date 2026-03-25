@echo off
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
if not exist "src\otpauth\assets\logo.ico" (
    echo 警告: 未找到logo.ico图标文件，将使用默认图标
    echo 您可以创建logo.ico文件来获得更好的用户体验
)

REM 构建可执行文件
echo 开始构建...
python -m PyInstaller build_windows.spec --clean

if %errorlevel% equ 0 (
    echo ========================================
    echo 构建成功！
    echo 可执行文件位置: dist\OTPAuth.exe
    echo ========================================
    echo 您可以运行 dist\OTPAuth.exe 来测试应用
) else (
    echo ========================================
    echo 构建失败！
    echo 请检查错误信息
    echo ========================================
)

pause
