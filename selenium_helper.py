from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager as WDM_ChromeDriverManager
from config import config
import time


# 全局 WebDriver 管理器实例
class WebDriverManager:
    """Selenium WebDriver 管理器，提供浏览器实例创建和配置"""

    def __init__(self):
        self._driver = None
        self._wait = None

    # 创建 WebDriver 实例
    def create_driver(self, headless: bool = None) -> webdriver.Chrome:
        """创建 Chrome WebDriver 实例"""
        if headless is None:
            headless = config.browser_headless

        chrome_options = Options()

        if headless:
            chrome_options.add_argument("--headless")

        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--disable-gpu")
        chrome_options.add_argument("--disable-extensions")
        chrome_options.add_argument("--disable-web-security")
        chrome_options.add_argument("--allow-running-insecure-content")

        chrome_options.add_argument(
            f"--window-size={config.viewport_width},{config.viewport_height}")

        service = Service(WDM_ChromeDriverManager().install())

        driver = webdriver.Chrome(service=service, options=chrome_options)

        driver.implicitly_wait(config.browser_timeout / 1000)
        driver.set_page_load_timeout(config.browser_timeout / 1000)

        return driver

    # 创建 WebDriverWait 实例
    def create_wait(self, driver: webdriver.Chrome, timeout: int = None) -> WebDriverWait:
        """创建 WebDriverWait 实例"""
        if timeout is None:
            timeout = config.browser_timeout / 1000
        return WebDriverWait(driver, timeout)

    # 登录操作
    def perform_login(self, driver: webdriver.Chrome) -> bool:
        """执行登录操作 - 优化版本，使用智能等待策略"""
        try:
            wait = self.create_wait(driver, 8)
            short_wait = WebDriverWait(driver, 3)

            driver.get(config.login_url)

            wait.until(EC.presence_of_element_located(
                (By.XPATH, "//input[@placeholder='请选择']")))
            print("登录页面加载完成")

            try:
                dropdowns = wait.until(
                    EC.presence_of_all_elements_located(
                        (By.XPATH, "//input[@placeholder='请选择']"))
                )
                print(f"找到 {len(dropdowns)} 个下拉菜单")

                if len(dropdowns) >= 2:
                    version_dropdown = wait.until(
                        EC.element_to_be_clickable(dropdowns[1])
                    )
                    version_dropdown.click()
                    print("成功点击版本选择下拉菜单")
                else:
                    print(f"下拉菜单数量不足: {len(dropdowns)}")
                    return False
            except Exception as e:
                print(f"点击版本下拉菜单失败: {str(e)}")
                return False

            try:
                login_option = None

                try:
                    wait.until(EC.presence_of_element_located(
                        (By.XPATH, "//ul[contains(@class, 'el-select-dropdown__list') or @role='listbox']")))

                    login_option = short_wait.until(
                        EC.element_to_be_clickable(
                            (By.XPATH, "/html/body/div[3]/div[1]/div[1]/ul/li[2]"))
                    )
                except Exception as e:
                    print(f"下拉菜单选项加载失败: {str(e)}")

                if login_option:
                    # 确保元素可点击后再点击
                    wait.until(EC.element_to_be_clickable(login_option))
                    login_option.click()
                    print("成功选择标准版7.0")
                else:
                    print("无法找到标准版7.0选项")
                    return False

            except Exception as e:
                print(f"选择标准版7.0过程中发生错误: {str(e)}")
                return False

            try:
                username_field = wait.until(
                    EC.element_to_be_clickable((By.CSS_SELECTOR,
                                                "input[placeholder='用户名/手机号/邮箱']"))
                )
                username_field.clear()
                username_field.send_keys(config.username)
                print(f"成功填写用户名: {config.username}")
            except Exception as e:
                print(f"填写用户名失败: {str(e)}")
                return False

            try:
                password_field = wait.until(
                    EC.element_to_be_clickable((By.CSS_SELECTOR,
                                                "input[placeholder='密码']"))
                )
                password_field.clear()
                password_field.send_keys(config.password)
                print("成功填写密码")
            except Exception as e:
                print(f"填写密码失败: {str(e)}")
                return False

            try:
                login_button = wait.until(
                    EC.element_to_be_clickable((By.CSS_SELECTOR,
                                                "button.el-button.logo-btn.el-button--primary.el-button--mini"))
                )
                print("找到登录按钮，准备点击")
                login_button.click()
                print("成功点击登录按钮")
            except Exception as e:
                print(f"使用精确选择器点击登录按钮失败: {str(e)}")
                try:
                    login_button = wait.until(
                        EC.element_to_be_clickable((By.TAG_NAME, "button"))
                    )
                    print("使用备用选择器找到登录按钮")
                    login_button.click()
                    print("使用备用方法成功点击登录按钮")
                except Exception as e2:
                    print(f"备用方法也失败: {str(e2)}")
                    return False

            print("等待登录处理...")

            try:
                WebDriverWait(driver, 15).until(
                    lambda d: "login" not in d.current_url or
                    d.find_elements(
                        By.CSS_SELECTOR, ".el-message--error, .error-message, .login-error")
                )

                current_url = driver.current_url
                if "login" not in current_url:
                    print(f"登录成功，URL: {current_url}")
                    return True
                else:
                    error_elements = driver.find_elements(
                        By.CSS_SELECTOR, ".el-message--error, .error-message, .login-error")
                    for error in error_elements:
                        if error.is_displayed():
                            print(f"发现错误消息: {error.text}")
                    print(f"登录失败 - 仍在登录页面: {current_url}")
                    return False

            except Exception as e:
                print(f"等待登录完成超时: {str(e)}")

                current_url = driver.current_url
                if "login" not in current_url:
                    print(f"登录成功（超时后检查），URL: {current_url}")
                    return True
                else:
                    print(f"登录失败 - 最终URL: {current_url}")

                    try:
                        driver.save_screenshot("login_failure.png")
                        print("已保存登录失败截图: login_failure.png")
                    except:
                        pass

                    return False

        except Exception as e:
            print(f"登录过程中发生错误: {str(e)}")
            import traceback
            traceback.print_exc()
            return False

    # 查找包含特定文本的元素
    def find_element_with_text(self, driver: webdriver.Chrome, selector: str, text: str):
        """查找包含特定文本的元素（模拟 Playwright 的 has-text 功能）"""
        elements = driver.find_elements(By.CSS_SELECTOR, selector)
        for element in elements:
            if text in element.text:
                return element
        return None

    # 等待包含特定文本的元素出现
    def wait_for_element_with_text(self, driver: webdriver.Chrome, selector: str, text: str, timeout: int = None):
        """等待包含特定文本的元素出现"""
        if timeout is None:
            timeout = config.browser_timeout / 1000

        wait = WebDriverWait(driver, timeout)

        def element_with_text_present(driver):
            element = self.find_element_with_text(driver, selector, text)
            return element if element else False

        try:
            return wait.until(element_with_text_present)
        except Exception as e:
            print(f"等待元素超时: {selector} 包含文本 '{text}' - {str(e)}")
            elements = driver.find_elements(By.CSS_SELECTOR, selector)
            print(f"找到 {len(elements)} 个匹配 '{selector}' 的元素:")
            for i, elem in enumerate(elements):
                try:
                    print(f"  元素 {i}: '{elem.text}'")
                except:
                    print(f"  元素 {i}: 无法获取文本")
            return None


webdriver_manager = WebDriverManager()
