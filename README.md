# Python Web 自动化测试项目

## 📖 项目简介

这是一个基于 Python 的 Web 自动化测试项目，专门为测试"标准版 7.0"Web 应用程序而设计。项目使用了现代化的测试工具栈，包括 Selenium WebDriver（用于浏览器自动化）和 pytest（用于测试框架），特别适合初级测试工程师和新手开发者学习和使用。

### 🎯 项目目的

- 提供一个完整的 Web 自动化测试解决方案
- 演示如何使用 Selenium WebDriver 进行浏览器自动化测试
- 展示测试最佳实践，包括会话管理和测试数据复用
- 为团队提供可维护和可扩展的测试框架

## 🛠️ 技术栈

- **Python 3.13+**: 编程语言
- **Selenium WebDriver**: 成熟稳定的浏览器自动化工具
- **webdriver-manager**: 自动管理浏览器驱动程序
- **pytest**: Python 测试框架
- **uv**: 快速的 Python 包管理器

## 📋 系统要求

- Python 3.13 或更高版本
- 操作系统：Windows、macOS 或 Linux
- 网络连接（用于访问测试目标网站）

## ⚡ 快速开始

如果你想快速开始使用，可以按照以下步骤：

```bash
# 1. 克隆项目
git clone <项目地址>
cd py-test

# 2. 安装依赖
uv sync

# 3. 配置环境变量
cp .env.example .env
# 编辑 .env 文件，设置 TEST_USERNAME 和 TEST_PASSWORD

# 4. 浏览器驱动会自动下载
# webdriver-manager 会自动下载和管理 Chrome 驱动

# 5. 运行测试
uv run pytest -v
```

## 🚀 安装和设置

### 步骤 1: 克隆项目

```bash
git clone <项目地址>
cd py-test
```

### 步骤 2: 安装依赖

项目使用 `uv` 作为包管理器，如果你还没有安装 uv，请先安装：

```bash
# 安装 uv（如果还没有安装）
curl -LsSf https://astral.sh/uv/install.sh | sh
```

然后安装项目依赖：

```bash
# 安装项目依赖
uv sync
```

### 步骤 3: 配置环境变量

项目使用环境变量来管理敏感信息，确保安全性：

```bash
# 复制环境变量示例文件
cp .env.example .env

# 编辑 .env 文件，填入实际的配置值
# 必须设置的变量：
# TEST_USERNAME=你的用户名
# TEST_PASSWORD=你的密码
```

**重要**: `.env` 文件包含敏感信息，已被添加到 `.gitignore` 中，不会被提交到版本控制系统。

### 步骤 4: 浏览器驱动管理

```bash
# webdriver-manager 会自动下载和管理浏览器驱动
# 无需手动安装，首次运行测试时会自动下载 Chrome 驱动
```

## 📁 项目结构

```text
py-test/
├── README.md                    # 项目说明文档（本文件）
├── pyproject.toml              # 项目配置和依赖管理
├── uv.lock                     # 依赖锁定文件
├── config.py                   # 配置管理模块
├── conftest.py                 # pytest 配置和共享测试装置
├── .env.example                # 环境变量示例文件
├── .env                        # 环境变量配置文件（需要手动创建）
├── pytest/                    # 测试文件目录
│   └── test_selenium.py       # 主要测试用例
├── selenium_helper.py         # Selenium WebDriver 辅助模块
└── __pycache__/               # Python 缓存文件（自动生成）
```

### 主要文件说明

- **`config.py`**: 配置管理模块，从环境变量读取敏感信息
- **`conftest.py`**: pytest 配置和共享的测试装置（fixtures），如浏览器驱动实例、登录会话等
- **`pytest/test_selenium.py`**: 包含具体的测试用例，测试 Web 应用的各种功能
- **`selenium_helper.py`**: Selenium WebDriver 辅助模块，提供浏览器管理和常用操作
- **`pyproject.toml`**: 项目配置文件，定义了依赖关系和项目元数据
- **`.env.example`**: 环境变量示例文件，展示需要配置的变量
- **`.env`**: 实际的环境变量配置文件（需要手动创建，包含敏感信息）

## 🎮 使用说明

### 运行所有测试

```bash
# 运行所有测试
uv run pytest

# 运行测试并显示详细输出
uv run pytest -v

# 运行测试并显示打印输出
uv run pytest -s
```

### 运行特定测试

```bash
# 运行特定测试文件
uv run pytest pytest/test_selenium.py

# 运行特定测试方法
uv run pytest pytest/test_selenium.py::TestWebApplicationComplete::test_login_verification

# 运行包含特定关键词的测试
uv run pytest -k "login"
```

### 调试模式运行

```bash
# 在测试失败时进入调试模式
uv run pytest --pdb

# 显示最慢的 10 个测试
uv run pytest --durations=10
```

## 🧪 测试用例说明

项目包含以下主要测试用例：

### 1. 登录验证测试 (`test_login_verification`)

- **目的**: 验证用户登录功能是否正常
- **测试内容**: 检查登录后的页面状态和 URL

### 2. 车间管理访问测试 (`test_workshop_management_access`)

- **目的**: 测试车间管理功能的访问权限
- **测试内容**: 验证车间管理按钮的可见性和点击功能

### 3. 设备管理访问测试 (`test_equipment_management_access`)

- **目的**: 测试设备管理功能的访问权限
- **测试内容**: 验证设备管理按钮的可见性和点击功能

## 🔧 配置说明

### 测试配置

项目使用了几个重要的测试装置（fixtures）来优化测试性能：

1. **`browser`**: 会话级别的浏览器驱动实例，在所有测试中共享
2. **`authenticated_driver`**: 预先登录的浏览器驱动，避免每个测试都重新登录
3. **`page`**: 函数级别的驱动实例
4. **`logged_in_page`**: 已登录状态的驱动实例

### 环境变量配置

项目使用环境变量来管理敏感信息，提高安全性。所有配置都通过 `.env` 文件或系统环境变量设置：

#### 必需的环境变量

- **`TEST_USERNAME`**: 测试用户名
- **`TEST_PASSWORD`**: 测试密码
- **`TEST_BASE_URL`**: 测试环境的基础 URL

#### 可选的环境变量（有默认值）

- **`BROWSER_HEADLESS`**: 是否使用无头模式（默认：`false`）
- **`BROWSER_TIMEOUT`**: 浏览器操作超时时间，单位毫秒（默认：`30000`）
- **`VIEWPORT_WIDTH`**: 浏览器视口宽度（默认：`1366`）
- **`VIEWPORT_HEIGHT`**: 浏览器视口高度（默认：`768`）

#### 配置方式

1. **使用 .env 文件（推荐）**:

   ```bash
   # 复制示例文件
   cp .env.example .env

   # 编辑 .env 文件
   TEST_USERNAME=your_username
   TEST_PASSWORD=your_password
   TEST_BASE_URL=http://xxxx.com
   ```

2. **使用系统环境变量**:

   ```bash
   export TEST_USERNAME=your_username
   export TEST_PASSWORD=your_password
   export TEST_BASE_URL=http://xxxx.com
   ```

## 🐛 常见问题解决

### 问题 1: 环境变量未设置

**错误信息**: `Missing required environment variables: TEST_USERNAME, TEST_PASSWORD`

**解决方案**:

```bash
# 方法1: 创建 .env 文件
cp .env.example .env
# 然后编辑 .env 文件，填入实际的用户名和密码

# 方法2: 设置环境变量
export TEST_USERNAME=your_username
export TEST_PASSWORD=your_password
```

### 问题 2: 浏览器驱动问题

**错误信息**: `WebDriverException: 'chromedriver' executable needs to be in PATH`

**解决方案**:

```bash
# webdriver-manager 会自动处理驱动下载
# 如果遇到问题，可以清理缓存重新下载
rm -rf ~/.wdm
```

### 问题 2: 配置文件权限问题

**错误信息**: `.env` 文件无法读取

**解决方案**:

```bash
# 检查文件是否存在
ls -la .env

# 如果不存在，创建文件
cp .env.example .env

# 设置适当的文件权限
chmod 600 .env
```

### 问题 3: 测试超时

**错误信息**: `TimeoutError: Timeout 30000ms exceeded`

**解决方案**:

- 检查网络连接
- 确认测试目标网站是否可访问
- 增加等待时间或优化选择器

### 问题 4: 登录失败

**错误信息**: `登录失败 - 仍在初始页面`

**解决方案**:

- 检查 `.env` 文件中的用户名和密码是否正确
- 确认测试网站是否正常运行
- 检查 `TEST_BASE_URL` 环境变量是否设置正确
- 检查页面元素选择器是否需要更新

### 问题 5: 依赖安装问题

**解决方案**:

```bash
# 清理缓存并重新安装
uv cache clean
uv sync --reinstall
```

## 📝 编写新测试

### 基本测试结构

```python
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium_helper import webdriver_manager

class TestNewFeature:
    def test_new_functionality(self, logged_in_page: webdriver.Chrome):
        """测试新功能"""
        # 导航到目标页面
        logged_in_page.get("目标URL")

        # 查找页面元素
        element = logged_in_page.find_element(By.CSS_SELECTOR, "选择器")

        # 执行操作
        element.click()

        # 验证结果
        assert element.is_displayed()
```

### 最佳实践

1. **使用描述性的测试名称**: 测试名称应该清楚地说明测试的目的
2. **添加适当的等待**: 使用 `WebDriverWait` 和 `expected_conditions` 确保页面加载完成
3. **使用可靠的选择器**: 优先使用 ID、data-testid 等稳定的选择器
4. **添加断言验证**: 每个测试都应该包含明确的断言来验证预期结果
5. **保持测试独立**: 每个测试应该能够独立运行，不依赖其他测试的状态

## 🔒 安全注意事项

1. **永远不要提交 `.env` 文件**: 该文件包含敏感信息，已被添加到 `.gitignore` 中
2. **使用强密码**: 在生产环境中使用强密码和安全的认证方式
3. **定期更新凭据**: 定期更换测试账户的密码
4. **限制访问权限**: 确保测试账户只有必要的权限
5. **环境隔离**: 在不同环境（开发、测试、生产）使用不同的凭据

## 🤝 贡献指南

1. Fork 项目
2. 创建功能分支 (`git checkout -b feature/新功能`)
3. 提交更改 (`git commit -am '添加新功能'`)
4. 推送到分支 (`git push origin feature/新功能`)
5. 创建 Pull Request

**注意**: 提交代码前请确保没有包含任何敏感信息（如密码、API 密钥等）

## 📞 获取帮助

如果你在使用过程中遇到问题：

1. 查看本文档的常见问题部分
2. 检查项目的 Issues 页面
3. 联系项目维护者

---

**祝你测试愉快！** 🎉
