# 项目结构说明

## 目录结构

```
otpauth/
├── .env.example              # 环境变量示例文件
├── .gitignore               # Git 忽略文件配置
├── LICENSE                  # MIT 许可证
├── Makefile                 # 项目管理命令
├── README.md                # 项目说明文档
├── pyproject.toml           # 项目配置文件（uv 管理）
├── src/                     # 源代码目录
│   └── otpauth/            # 主包
│       ├── __init__.py     # 包初始化
│       ├── main.py         # 应用入口
│       ├── core/           # 核心业务逻辑
│       │   ├── __init__.py
│       │   ├── otp.py      # OTP 生成逻辑（TOTP/HOTP）
│       │   └── storage.py  # 账户数据存储
│       ├── ui/             # 用户界面模块
│       │   ├── __init__.py
│       │   ├── main_window.py  # 主窗口
│       │   └── widgets/        # 自定义 UI 组件
│       │       ├── __init__.py
│       │       ├── account_list.py  # 账户列表组件
│       │       └── otp_display.py   # OTP 显示组件
│       └── utils/          # 工具函数
│           ├── __init__.py
│           └── constants.py    # 常量定义
├── tests/                  # 测试目录
│   ├── __init__.py
│   ├── test_otp.py        # OTP 生成器测试
│   └── test_storage.py    # 存储模块测试
└── assets/                 # 资源文件目录
    └── icons/             # 图标文件
```

## 模块说明

### 核心模块 (core/)

- **otp.py**: 实现 TOTP/HOTP 算法
  - 支持多种哈希算法（SHA1、SHA256、SHA512）
  - 可配置 OTP 码位数（默认 6 位）
  - 可配置时间步长（默认 30 秒）

- **storage.py**: 账户数据持久化
  - JSON 格式存储
  - 支持增删改查操作
  - 自动生成唯一账户 ID

### UI 模块 (ui/)

- **main_window.py**: 应用主窗口
  - 使用 ttk 组件实现现代化界面
  - 响应式布局
  - 可扩展的菜单和工具栏

- **widgets/**: 自定义 UI 组件
  - **otp_display.py**: OTP 码显示组件，支持复制功能
  - **account_list.py**: 账户列表组件，支持选择和删除

### 工具模块 (utils/)

- **constants.py**: 应用常量定义
  - UI 尺寸配置
  - OTP 默认参数
  - 颜色主题

## 使用 uv 管理项目

### 安装依赖

```bash
uv sync
```

### 运行应用

```bash
uv run python src/otpauth/main.py
```

### 运行测试

```bash
uv run pytest
```

### 代码格式化

```bash
uv run black src/ tests/
uv run ruff check --fix src/ tests/
```

### 类型检查

```bash
uv run mypy src/
```

## 使用 Makefile

项目提供了 Makefile 来简化常用操作：

```bash
make help      # 显示所有可用命令
make install   # 安装依赖
make run       # 运行应用
make test      # 运行测试
make test-cov  # 运行测试并生成覆盖率报告
make lint      # 运行代码检查
make format    # 格式化代码
make clean     # 清理临时文件
make dev       # 设置开发环境
```

## 开发工作流

1. **克隆项目**
   ```bash
   git clone <repository-url>
   cd otpauth
   ```

2. **安装依赖**
   ```bash
   make install
   ```

3. **运行应用**
   ```bash
   make run
   ```

4. **开发新功能**
   - 在相应模块中添加代码
   - 编写测试用例
   - 运行测试确保功能正常

5. **代码质量检查**
   ```bash
   make lint
   make format
   ```

6. **提交代码**
   ```bash
   git add .
   git commit -m "描述你的更改"
   git push
   ```

## 扩展建议

1. **添加更多 OTP 算法**
   - Steam Guard OTP
   - Yandex OTP

2. **增强 UI 功能**
   - 添加主题切换
   - 支持多语言
   - 添加系统托盘图标

3. **安全增强**
   - 添加密码保护
   - 支持生物识别解锁
   - 数据加密存储

4. **导入导出功能**
   - 支持 QR 码扫描
   - 导出为 JSON/CSV
   - 从其他认证器导入

