# 快速开始指南

## 前置要求

- Python 3.12 或更高版本
- uv 包管理器（[安装指南](https://github.com/astral-sh/uv)）

## 安装步骤

### 1. 安装 uv

```bash
# macOS/Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# Windows
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"

# 使用 pip 安装
pip install uv
```

### 2. 克隆或创建项目

```bash
cd /Users/waiwai/PycharmProjects/otpauth
```

### 3. 安装依赖

```bash
uv sync
```

这会创建虚拟环境并安装所有依赖。

### 4. 运行应用

```bash
uv run python src/otpauth/main.py
```

或者使用 Makefile：

```bash
make run
```

## 开发环境设置

### 安装开发依赖

```bash
uv sync --extra dev
```

### 运行测试

```bash
# 运行所有测试
uv run pytest

# 运行特定测试文件
uv run pytest tests/test_otp.py

# 显示详细输出
uv run pytest -v

# 生成覆盖率报告
uv run pytest --cov=src/otpauth --cov-report=html
```

### 代码格式化和检查

```bash
# 格式化代码
uv run black src/ tests/

# 检查代码风格
uv run ruff check src/ tests/

# 自动修复可修复的问题
uv run ruff check --fix src/ tests/

# 类型检查
uv run mypy src/
```

## 项目结构概览

```
otpauth/
├── src/otpauth/          # 源代码
│   ├── main.py          # 应用入口
│   ├── core/            # 核心逻辑（OTP 生成、存储）
│   ├── ui/              # 用户界面
│   └── utils/           # 工具函数
├── tests/               # 测试代码
└── pyproject.toml       # 项目配置
```

## 常用命令

| 命令 | 说明 |
|------|------|
| `make install` | 安装依赖 |
| `make run` | 运行应用 |
| `make test` | 运行测试 |
| `make lint` | 代码检查 |
| `make format` | 格式化代码 |
| `make clean` | 清理临时文件 |

## 下一步

1. 阅读 [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md) 了解详细的项目结构
2. 查看 [README.md](README.md) 了解项目功能
3. 开始开发你的功能！

## 故障排除

### 问题：找不到 uv 命令

**解决方案**：确保 uv 已正确安装并添加到 PATH 中。

### 问题：虚拟环境未创建

**解决方案**：运行 `uv sync` 重新创建虚拟环境。

### 问题：导入错误

**解决方案**：确保使用 `uv run` 运行 Python 脚本，而不是直接使用 `python`。

### 问题：测试失败

**解决方案**：
1. 确保已安装开发依赖：`uv sync --extra dev`
2. 检查 Python 版本是否符合要求（>= 3.12）
3. 查看详细的错误信息：`uv run pytest -v`

