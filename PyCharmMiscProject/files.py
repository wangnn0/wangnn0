
from selenium import webdriver

from selenium.webdriver.chrome.service import Service
driver = webdriver.Chrome(service=Service("chromedriver.exe"))

driver.get("https://www.baidu.com")

driver.quit()