# 运行应用指南

## 方法一：使用 uv 运行（推荐）

```bash
uv run python src/otpauth/main.py
```

## 方法二：使用 Makefile

```bash
make run
```

## 方法三：使用测试脚本

```bash
python test_app.py
```

## 方法四：直接运行

```bash
# 首先激活虚拟环境
source .venv/bin/activate

# 然后运行
python src/otpauth/main.py
```

## 方法五：使用命令行入口

```bash
uv run otpauth
```

## 预期效果

运行后，你应该看到一个窗口，包含：

1. **标题栏**：显示 "OTPAuth"
2. **主标题**：显示 "OTP 认证器"
3. **欢迎信息**：显示应用介绍和功能特点
4. **两个按钮**：
   - "添加账户" 按钮
   - "设置" 按钮
5. **状态栏**：底部显示 "就绪"

## 窗口特性

- 窗口尺寸：600x400 像素
- 最小尺寸：400x300 像素
- 窗口自动居中显示
- 响应式布局，可调整大小

## 按钮功能

点击按钮后，状态栏会显示相应的提示信息：
- 点击 "添加账户"：显示 "添加账户功能待实现..."
- 点击 "设置"：显示 "设置功能待实现..."

## 故障排除

### 问题：找不到 uv 命令

**解决方案**：确保已安装 uv 并添加到 PATH

```bash
# 安装 uv
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### 问题：虚拟环境未创建

**解决方案**：运行以下命令创建虚拟环境

```bash
uv sync
```

### 问题：导入错误

**解决方案**：确保使用 `uv run` 运行，而不是直接使用 `python`

### 问题：窗口无法显示

**解决方案**：
1. 确保系统支持图形界面
2. 检查是否有其他 Python 进程占用
3. 尝试重启终端

## 运行测试

```bash
# 运行所有测试
uv run pytest

# 运行主窗口测试
uv run pytest tests/test_main.py -v

# 运行测试并查看输出
python tests/test_main.py
```

## 开发模式

```bash
# 安装开发依赖
uv sync --extra dev

# 运行测试
make test

# 代码格式化
make format

# 代码检查
make lint
```

## 下一步

应用窗口已经可以正常打开！接下来你可以：

1. 实现添加账户功能
2. 实现设置功能
3. 集成 OTP 生成器
4. 添加账户列表显示
5. 实现数据持久化

查看 `PROJECT_STRUCTURE.md` 了解项目结构，查看 `QUICKSTART.md` 了解开发流程。

