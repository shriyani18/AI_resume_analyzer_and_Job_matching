# webdriver_utils.py
import platform
import streamlit as st
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options

# Optional managers
try:
    from webdriver_manager.chrome import ChromeDriverManager
    WEBDRIVER_MANAGER_AVAILABLE = True
except ImportError:
    WEBDRIVER_MANAGER_AVAILABLE = False

try:
    import chromedriver_autoinstaller
    AUTOINSTALLER_AVAILABLE = True
except ImportError:
    AUTOINSTALLER_AVAILABLE = False


def setup_webdriver(headless=True):
    """
    Setup and return a Chrome WebDriver with multiple fallbacks:
    1. chromedriver_autoinstaller
    2. webdriver-manager
    3. Default system path
    """
    options = Options()
    if headless:
        options.add_argument("--headless=new")  # newer headless mode
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_argument(
        "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
    )

    # 1️⃣ Try chromedriver_autoinstaller
    if AUTOINSTALLER_AVAILABLE:
        try:
            path = chromedriver_autoinstaller.install()
            driver = webdriver.Chrome(service=Service(path), options=options)
            st.success("✅ Chrome WebDriver initialized via chromedriver_autoinstaller!")
            return driver
        except Exception as e:
            st.warning(f"chromedriver_autoinstaller failed: {e}")

    # 2️⃣ Try webdriver-manager
    if WEBDRIVER_MANAGER_AVAILABLE:
        try:
            driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
            st.success("✅ Chrome WebDriver initialized via webdriver-manager!")
            return driver
        except Exception as e:
            st.warning(f"webdriver-manager failed: {e}")

    # 3️⃣ Try default system path
    try:
        driver = webdriver.Chrome(options=options)
        st.success("✅ Chrome WebDriver initialized from system path!")
        return driver
    except Exception as e:
        st.error(f"Failed to initialize Chrome WebDriver from system path: {e}")

    st.error("❌ Chrome WebDriver could not be initialized. Please install Chrome and chromedriver.")
    return None
