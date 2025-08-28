import os
from typing import Optional
from dotenv import load_dotenv

# 加载 .env 文件（如果存在）
load_dotenv()


class TestConfig:
    """测试配置管理类，从环境变量读取敏感信息"""

    def __init__(self):
        self._validate_required_env_vars()

    @property
    def base_url(self) -> str:
        """获取测试基础URL"""
        return os.getenv("TEST_BASE_URL")

    @property
    def username(self) -> str:
        """获取测试用户名"""
        username = os.getenv("TEST_USERNAME")
        if not username:
            raise ValueError("TEST_USERNAME environment variable is required")
        return username

    @property
    def password(self) -> str:
        """获取测试密码"""
        password = os.getenv("TEST_PASSWORD")
        if not password:
            raise ValueError("TEST_PASSWORD environment variable is required")
        return password

    @property
    def login_url(self) -> str:
        """获取登录页面URL"""
        return f"{self.base_url}/?#/"

    @property
    def home_url(self) -> str:
        """获取主页URL"""
        return f"{self.base_url}/?#/home"

    @property
    def browser_headless(self) -> bool:
        """获取浏览器是否无头模式"""
        return os.getenv("BROWSER_HEADLESS", "false").lower() == "true"

    @property
    def browser_timeout(self) -> int:
        """获取浏览器超时时间（毫秒）"""
        return int(os.getenv("BROWSER_TIMEOUT", "30000"))

    @property
    def viewport_width(self) -> int:
        """获取浏览器视口宽度"""
        return int(os.getenv("VIEWPORT_WIDTH", "1366"))

    @property
    def viewport_height(self) -> int:
        """获取浏览器视口高度"""
        return int(os.getenv("VIEWPORT_HEIGHT", "768"))

    def _validate_required_env_vars(self) -> None:
        """验证必需的环境变量是否设置"""
        required_vars = ["TEST_USERNAME", "TEST_PASSWORD"]
        missing_vars = []

        for var in required_vars:
            if not os.getenv(var):
                missing_vars.append(var)

        if missing_vars:
            raise ValueError(
                f"Missing required environment variables: {', '.join(missing_vars)}\n"
                f"Please set these environment variables before running tests."
            )


# 全局配置实例
config = TestConfig()
