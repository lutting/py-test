import pytest
from selenium import webdriver
from selenium_helper import webdriver_manager
from config import config


@pytest.fixture(scope="session")
def browser():
    """为会话创建浏览器实例"""
    driver = webdriver_manager.create_driver()
    yield driver
    driver.quit()


@pytest.fixture(scope="session")
def authenticated_driver(browser):
    """创建一个经过身份验证的浏览器驱动，在整个会话中持续存在"""

    # 执行登录
    login_success = webdriver_manager.perform_login(browser)

    if not login_success:
        print("警告: 登录可能未完全成功，但继续使用驱动")

    yield browser


@pytest.fixture(scope="function")
def page(authenticated_driver):
    """使用经过身份验证的驱动创建新的浏览器会话"""
    yield authenticated_driver


@pytest.fixture(scope="function")
def logged_in_page(authenticated_driver):
    """创建具有经过身份验证会话的驱动 - 向后兼容性别名"""
    # 导航到主页以确保我们在正确的位置
    authenticated_driver.get(config.home_url)
    import time
    time.sleep(1)
    yield authenticated_driver
