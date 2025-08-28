import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium_helper import webdriver_manager
from config import config
import time


class TestWebApplicationComplete:
    """完整的测试套件，展示会话级登录优化的最佳实践"""

    # 验证登录状态
    def test_login_verification(self, page: webdriver.Chrome):
        """验证会话登录状态 - 使用已认证的驱动"""
        # 导航到主页验证登录状态
        page.get(config.home_url)
        time.sleep(1)

        current_url = page.current_url
        print(f"当前页面URL: {current_url}")

        assert "login" not in current_url, f"应该已经登录，但当前在: {current_url}"
        assert "home" in current_url or current_url.endswith(
            "/?#/"), f"应该在主页，当前URL: {current_url}"

    # 测试访问车间管理
    def test_workshop_management_access(self, logged_in_page: webdriver.Chrome):
        """测试访问车间管理 - 复用会话登录状态"""
        print("测试车间管理访问...")

        # 查找车间管理按钮
        workshop_button = webdriver_manager.find_element_with_text(
            logged_in_page, "ul[role='menubar'] li", "车间管理")

        assert workshop_button is not None, "车间管理按钮应该可见"
        assert workshop_button.is_displayed(), "车间管理按钮应该可见"

        workshop_button.click()
        time.sleep(2)

        # 验证 url 是否包含 "车间管理" 或 "menu"
        current_url = logged_in_page.current_url
        print(f"车间管理页面URL: {current_url}")
        assert "车间管理" in current_url or "menu" in current_url

    # 测试访问设备管理
    def test_equipment_management_access(self, logged_in_page: webdriver.Chrome):
        """测试访问设备管理 - 复用会话登录状态"""
        print("测试设备管理访问...")

        # 查找设备管理按钮
        equipment_button = webdriver_manager.find_element_with_text(
            logged_in_page, "ul[role='menubar'] li", "设备管理")

        assert equipment_button is not None, "设备管理按钮应该可见"
        assert equipment_button.is_displayed(), "设备管理按钮应该可见"

        equipment_button.click()
        time.sleep(2)

        # 验证 url 是否包含 "设备管理" 或 "menu"
        current_url = logged_in_page.current_url
        print(f"设备管理页面URL: {current_url}")
        assert "设备管理" in current_url or "menu" in current_url
