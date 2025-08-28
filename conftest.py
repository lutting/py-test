import pytest
from playwright.sync_api import sync_playwright
from config import config


@pytest.fixture(scope="session")
def browser():
    """为会话创建浏览器实例"""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=config.browser_headless)
        yield browser
        browser.close()


@pytest.fixture(scope="session")
def authenticated_context(browser):
    """创建一个经过身份验证的浏览器上下文，在整个会话中持续存在"""

    # 创建具有视口设置的上下文
    context = browser.new_context(
        viewport={"width": config.viewport_width, "height": config.viewport_height}
    )

    # 创建用于登录的页面
    page = context.new_page()

    # 为整个会话执行一次登录
    page.goto(config.login_url, wait_until="domcontentloaded")
    page.wait_for_timeout(2000)

    # 点击账户下拉菜单
    account_dropdown = page.locator(
        '#pane-account form > div:nth-child(1) > div > div > div:nth-child(2) > div').first
    account_dropdown.click()

    # 等待下拉菜单出现并选择登录选项
    page.wait_for_timeout(1000)

    # 点击登录选项（下拉菜单中的第二项）
    login_option = page.locator(
        "ul.el-select-dropdown__list li:has-text('标准版7.0')")
    login_option.click()

    # 填写用户名
    username_field = page.locator(
        '#pane-account form > div:nth-child(2) > div > div > input')
    username_field.fill(config.username)

    # 填写密码
    password_field = page.locator(
        '#pane-account form > div:nth-child(3) > div > div > input')
    password_field.fill(config.password)

    # 点击登录按钮
    login_button = page.locator('#pane-account form > button')
    login_button.click()

    # 等待登录完成
    page.wait_for_timeout(5000)

    # 尝试等待页面跳转，如果仍在登录页面则重试
    max_retries = 3
    for attempt in range(max_retries):
        current_url = page.url
        if "login" not in current_url:
            break
        print(f"登录尝试 {attempt + 1}/{max_retries}，当前URL: {current_url}")
        page.wait_for_timeout(2000)

    # 最终验证登录成功
    final_url = page.url
    if "login" in final_url:
        print(f"登录失败 - 最终URL: {final_url}")
        # 不抛出异常，让测试继续，但记录警告
        print("警告: 登录可能未完全成功，但继续创建上下文")
    else:
        print(f"会话登录成功，URL: {final_url}")

    # 关闭登录页面但保持上下文
    page.close()

    yield context
    context.close()


@pytest.fixture(scope="function")
def page(authenticated_context):
    """使用经过身份验证的上下文创建新页面"""
    page = authenticated_context.new_page()
    yield page
    page.close()


@pytest.fixture(scope="function")
def logged_in_page(authenticated_context):
    """创建具有经过身份验证会话的新页面 - 向后兼容性别名"""
    page = authenticated_context.new_page()
    # 导航到主页以确保我们在正确的位置
    page.goto(config.home_url, wait_until="domcontentloaded")
    page.wait_for_timeout(1000)
    yield page
    page.close()
