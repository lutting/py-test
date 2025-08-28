import pytest
from playwright.sync_api import Page
from config import config


class TestWebApplicationComplete:
    """完整的测试套件，展示会话级登录优化的最佳实践"""

    def test_login_verification(self, page: Page):
        """验证会话登录状态 - 使用已认证的上下文"""
        # 导航到主页验证登录状态
        page.goto(config.home_url, wait_until="domcontentloaded")
        page.wait_for_timeout(1000)

        current_url = page.url
        print(f"当前页面URL: {current_url}")

        # 验证我们已经登录（不在登录页面）
        assert "login" not in current_url, f"应该已经登录，但当前在: {current_url}"
        assert "home" in current_url or current_url.endswith(
            "/?#/"), f"应该在主页，当前URL: {current_url}"

    def test_workshop_management_access(self, logged_in_page: Page):
        """测试访问车间管理 - 复用会话登录状态"""
        print("测试车间管理访问...")

        # 查找车间管理按钮
        workshop_button = logged_in_page.locator(
            "ul[role='menubar'] li:has-text('车间管理')")

        # 验证按钮存在且可点击
        assert workshop_button.is_visible(), "车间管理按钮应该可见"

        # 点击按钮
        workshop_button.click()
        logged_in_page.wait_for_timeout(2000)

        # 验证导航成功
        current_url = logged_in_page.url
        print(f"车间管理页面URL: {current_url}")
        assert "车间管理" in current_url or "menu" in current_url

    def test_equipment_management_access(self, logged_in_page: Page):
        """测试访问设备管理 - 复用会话登录状态"""
        print("测试设备管理访问...")

        # 查找设备管理按钮
        equipment_button = logged_in_page.locator(
            "ul[role='menubar'] li:has-text('设备管理')")

        # 验证按钮存在且可点击
        assert equipment_button.is_visible(), "设备管理按钮应该可见"

        # 点击按钮
        equipment_button.click()
        logged_in_page.wait_for_timeout(2000)

        # 验证导航成功
        current_url = logged_in_page.url
        print(f"设备管理页面URL: {current_url}")
        assert "设备管理" in current_url or "menu" in current_url
