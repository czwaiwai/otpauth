#!/usr/bin/env python3
"""
macOS/Linux 跨平台构建 Windows 可执行程序脚本
使用 PyInstaller 的跨平台功能
"""

import os
import sys
import platform
import subprocess
import shutil
from pathlib import Path

def check_cross_platform_support():
    """检查跨平台支持"""
    print("=" * 60)
    print("OTPAuth 跨平台 Windows 构建工具")
    print("=" * 60)
    print(f"当前系统: {platform.system()}")
    print(f"Python版本: {sys.version}")
    print(f"工作目录: {os.getcwd()}")
    print("=" * 60)
    
    # 检查PyInstaller
    try:
        import PyInstaller
        print(f"✓ PyInstaller已安装: {PyInstaller.__version__}")
        
        # 检查是否支持跨平台构建
        result = subprocess.run([sys.executable, "-m", "PyInstaller", "--help"], 
                              capture_output=True, text=True)
        if "--target-arch" in result.stdout:
            print("✓ PyInstaller支持跨平台构建")
            return True
        else:
            print("⚠ PyInstaller版本可能不支持跨平台构建")
            return False
            
    except ImportError:
        print("✗ PyInstaller未安装")
        return False

def install_cross_platform_tools():
    """安装跨平台构建工具"""
    print("\n正在安装跨平台构建工具...")
    
    # 安装最新版PyInstaller
    subprocess.check_call([sys.executable, "-m", "pip", "install", "--upgrade", "pyinstaller"])
    
    # 安装PE文件处理工具（可选，用于高级功能）
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "pefile"])
        print("✓ 安装了PE文件处理工具")
    except:
        print("⚠ 未安装PE文件处理工具，某些功能可能受限")
    
    print("✓ 跨平台工具安装完成")

def create_github_actions_workflow():
    """创建GitHub Actions工作流文件"""
    workflow_dir = ".github/workflows"
    os.makedirs(workflow_dir, exist_ok=True)
    
    workflow_content = '''name: Build Windows Executable

on:
  push:
    branches: [ main, master ]
  pull_request:
    branches: [ main, master ]
  workflow_dispatch:

jobs:
  build-windows:
    runs-on: windows-latest
    
    strategy:
      matrix:
        python-version: ["3.12"]
    
    steps:
    - name: Checkout code
      uses: actions/checkout@v4
    
    - name: Set up Python ${{ matrix.python-version }}
      uses: actions/setup-python@v4
      with:
        python-version: ${{ matrix.python-version }}
    
    - name: Cache pip packages
      uses: actions/cache@v3
      with:
        path: ~\AppData\Local\pip\Cache
        key: ${{ runner.os }}-pip-${{ hashFiles('**/requirements.txt') }}
        restore-keys: |
          ${{ runner.os }}-pip-
    
    - name: Install dependencies
      run: |
        python -m pip install --upgrade pip
        pip install pyinstaller
        pip install -e .
    
    - name: Build executable
      run: |
        python -m PyInstaller build_windows.spec --clean
    
    - name: Test executable
      run: |
        Start-Process -FilePath ".\dist\OTPAuth.exe" -ArgumentList "--test-mode" -Wait -PassThru
    
    - name: Create release archive
      run: |
        Compress-Archive -Path ".\dist\*" -DestinationPath "OTPAuth-Windows.zip"
    
    - name: Upload build artifacts
      uses: actions/upload-artifact@v4
      with:
        name: OTPAuth-Windows-${{ matrix.python-version }}
        path: |
          dist/
          OTPAuth-Windows.zip
        retention-days: 30
    
    - name: Upload release archive
      uses: actions/upload-artifact@v4
      with:
        name: OTPAuth-Windows-Release
        path: OTPAuth-Windows.zip
        retention-days: 90
'''
    
    workflow_path = f"{workflow_dir}/build-windows.yml"
    with open(workflow_path, "w", encoding="utf-8") as f:
        f.write(workflow_content)
    
    print(f"✓ 创建GitHub Actions工作流: {workflow_path}")

def main():
    """主函数"""
    try:
        # 检查环境
        if not check_cross_platform_support():
            print("\n安装跨平台支持...")
            install_cross_platform_tools()
        
        print("\n" + "=" * 60)
        print("选择构建方案:")
        print("1. GitHub Actions自动化构建（推荐）")
        print("2. 直接跨平台构建")
        print("3. 查看方案说明")
        print("=" * 60)
        
        choice = input("\n请选择 (1-3，默认1): ").strip() or "1"
        
        if choice == "1":
            print("\n方案1: GitHub Actions自动化构建（推荐）")
            print("=" * 40)
            create_github_actions_workflow()
            print("\n✓ 已创建GitHub Actions工作流")
            print("\n下一步操作:")
            print("1. 将代码推送到GitHub仓库")
            print("2. 进入GitHub仓库的Actions页面")
            print("3. 等待自动构建完成（约5-10分钟）")
            print("4. 下载构建好的Windows可执行文件")
            print("\n优点：")
            print("- 完全免费")
            print("- 自动化构建")
            print("- 云端完成，无需本地资源")
            print("- 每次推送代码都会自动构建")
            
        elif choice == "2":
            print("\n方案2: 直接跨平台构建")
            print("=" * 40)
            print("\n⚠  重要提醒:")
            print("虽然PyInstaller支持跨平台构建，但在非Windows系统上")
            print("构建的Windows可执行文件可能存在兼容性问题。")
            print("\n建议：")
            print("- 仅用于测试和开发")
            print("- 生产环境建议使用GitHub Actions")
            print("\n如果仍要继续，请运行:")
            print("python -m PyInstaller build_windows.spec --clean")
            
        elif choice == "3":
            print("\n方案说明:")
            print("1. GitHub Actions: 最推荐，完全免费且自动化")
            print("2. 直接跨平台: 适合快速测试，但可能有兼容性问题")
            
        else:
            print("无效选择，使用默认方案1")
            create_github_actions_workflow()
        
        print("\n" + "=" * 60)
        print("跨平台构建配置完成！")
        print("=" * 60)
        
        if choice == "1":
            print("\n🎯 推荐方案：GitHub Actions")
            print("\n步骤总结:")
            print("1. 创建GitHub仓库")
            print("2. 推送代码到仓库")
            print("3. 进入Actions页面查看构建进度")
            print("4. 下载构建完成的Windows可执行文件")
            print("\n整个过程完全免费且自动化！")
        
    except KeyboardInterrupt:
        print("\n\n用户中断操作")
        return 1
    except Exception as e:
        print(f"\n✗ 配置过程中出现错误: {e}")
        return 1
    
    return 0

if __name__ == "__main__":
    sys.exit(main())