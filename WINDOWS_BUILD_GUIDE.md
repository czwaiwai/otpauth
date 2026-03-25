# Windows可执行程序打包指南

## 📦 打包概述

本指南将帮助你将OTPAuth应用打包成Windows可执行程序，实现双击即可运行，无需安装Python环境。

## 🛠️ 打包工具：PyInstaller

PyInstaller是一个流行的Python打包工具，可以将Python脚本及其所有依赖项打包成独立的可执行文件。

## 📋 打包前准备

### 1. 系统要求
- Windows 7 或更高版本
- Python 3.8 或更高版本
- 约500MB可用磁盘空间

### 2. 安装依赖
```bash
pip install pyinstaller
```

### 3. 项目结构确认
确保项目结构如下：
```
otpauth/
├── src/otpauth/
│   ├── main.py              # 主入口
│   ├── ui/
│   ├── core/
│   ├── utils/
│   └── assets/
│       ├── logo.png
│       └── logo.ico         # 应用图标
├── build_windows.spec       # PyInstaller配置
├── build_windows.bat        # 构建脚本
└── setup_windows_exe.py     # 配置工具
```

## 🚀 快速开始

### 方法1：自动构建（推荐）
1. 将整个项目文件夹复制到Windows系统
2. 双击运行 `build_windows.bat`
3. 等待构建完成
4. 在 `dist/OTPAuth.exe` 找到可执行文件

### 方法2：手动构建
```bash
python -m PyInstaller build_windows.spec --clean
```

## 📁 生成的文件

构建完成后，在 `dist/` 目录下会生成：
```
dist/
├── OTPAuth.exe              # 主可执行文件
├── README_WINDOWS.txt       # 使用说明
└── ...                      # 依赖文件
```

## 🎯 使用说明

### 运行应用
1. 双击 `OTPAuth.exe`
2. 首次运行可能会显示Windows安全警告，选择"运行"
3. 应用界面将显示OTP认证器主窗口

### 添加账户
1. 点击菜单栏 "文件" → "添加账户"
2. 填写账户信息（发行方、账户名、密钥）
3. 点击"保存"

### 复制动态码
1. 单击表格中的账户行
2. 动态码将自动复制到剪贴板

## ⚠️ 注意事项

### 安全警告
- Windows可能会显示安全警告，这是正常的
- 选择"更多信息" → "仍然运行"
- 可以考虑为应用签名以避免警告

### 系统要求
- 需要.NET Framework 4.5或更高版本（Windows 10默认包含）
- 建议以管理员权限运行（某些系统可能需要）

### 文件位置
- 建议将整个`dist`文件夹复制到合适位置（如`C:\Program Files`）
- 可以创建`OTPAuth.exe`的桌面快捷方式
- 不要删除`dist`文件夹中的任何文件

## 🔧 高级配置

### 自定义图标
1. 准备.ico格式的图标文件（推荐256x256像素）
2. 替换 `src/otpauth/assets/logo.ico`
3. 重新构建

### 单文件模式
修改 `build_windows.spec` 中的 `EXE` 部分：
```python
exe = EXE(
    # ... 其他参数 ...
    console=False,      # 无控制台窗口
    onefile=True,       # 单文件模式（所有内容打包到一个exe）
)
```

### 添加版本信息
在 `build_windows.spec` 中添加：
```python
# 版本信息
version_info = """
VSVersionInfo(
  ffi=FixedFileInfo(
    filevers=(0, 1, 0, 0),
    prodvers=(0, 1, 0, 0),
    mask=0x3f,
    flags=0x0,
    OS=0x4,
    fileType=0x1,
    subtype=0x0,
    date=(0, 0)
  ),
  kids=[
    StringFileInfo([
      StringTable(
        '040904b0',
        [StringStruct('CompanyName', 'OTPAuth'),
        StringStruct('FileDescription', 'OTP认证器'),
        StringStruct('FileVersion', '0.1.0'),
        StringStruct('InternalName', 'OTPAuth'),
        StringStruct('LegalCopyright', '© 2026 OTPAuth'),
        StringStruct('OriginalFilename', 'OTPAuth.exe'),
        StringStruct('ProductName', 'OTPAuth'),
        StringStruct('ProductVersion', '0.1.0')])
    ]),
    VarFileInfo([VarStruct('Translation', [1033, 1200])])
  ]
)
"""
```

## 🐛 故障排除

### 构建失败
1. **检查Python版本**：确保Python 3.8+
2. **检查磁盘空间**：确保有足够空间
3. **重新安装PyInstaller**：`pip install --force-reinstall pyinstaller`
4. **清理构建缓存**：删除`build/`和`dist/`文件夹

### 运行失败
1. **缺少依赖**：确保所有依赖都已安装
2. **防病毒软件**：临时禁用防病毒软件
3. **系统权限**：以管理员身份运行
4. **查看错误日志**：在命令行运行查看具体错误

### 性能问题
1. **首次启动慢**：这是正常的，后续会快很多
2. **文件较大**：PyInstaller打包会包含Python解释器，文件较大是正常的

## 📊 构建选项对比

| 模式 | 优点 | 缺点 | 文件大小 |
|------|------|------|----------|
| 单文件模式 | 只有一个exe文件，便于分发 | 启动较慢，可能被误报为病毒 | 较大 |
| 多文件模式 | 启动快，文件结构清晰 | 多个文件，需要保持目录结构 | 较小 |

## 🔄 更新应用

### 更新代码后重新构建
1. 修改代码并测试
2. 运行 `build_windows.bat` 重新构建
3. 替换旧的`dist`文件夹

### 版本管理
- 在文件名中包含版本号：`OTPAuth_v0.1.0.exe`
- 保留旧版本作为备份
- 记录每个版本的变更

## 📚 相关资源

- [PyInstaller官方文档](https://pyinstaller.readthedocs.io/)
- [Windows应用打包最佳实践](https://docs.microsoft.com/en-us/windows/apps/)
- [代码签名指南](https://docs.microsoft.com/en-us/windows-hardware/drivers/install/authenticode)

---

**打包完成后，你就可以获得一个专业的Windows桌面应用了！** 🎉