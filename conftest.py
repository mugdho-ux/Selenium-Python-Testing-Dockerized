import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager


@pytest.fixture(params=["chrome"], scope="class")
def setup(request):
    browser = request.param
    driver = None

    if browser == "chrome":
        options = webdriver.ChromeOptions()
        # ✅ Docker-friendly flags
        options.add_argument("--headless=new")             # Run in headless mode
        options.add_argument("--no-sandbox")               # Needed inside Docker
        options.add_argument("--disable-dev-shm-usage")    # Avoid /dev/shm issues
        options.add_argument("--disable-gpu")              # GPU not needed in Docker
        options.add_argument("--remote-debugging-port=9222")
        options.add_argument("--user-data-dir=/tmp/chrome-data")  # Unique profile dir
        options.add_argument("--start-maximized")

        # Auto-manage correct ChromeDriver version
        service = ChromeService(ChromeDriverManager(driver_version="140").install())
        driver = webdriver.Chrome(service=service, options=options)

    url = "https://www.automationexercise.com/"
    driver.get(url)
    request.cls.driver = driver

    yield
    driver.quit()
