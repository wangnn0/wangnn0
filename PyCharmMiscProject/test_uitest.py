
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

import allure,os
def test_shez():
    #设置浏览器持久化
    laq = Options()
    #关闭沙盒状态
    laq.add_argument("--no-sandbox")
    #保持浏览器持久开启
    laq.add_experimental_option("detach", True)


    dir = webdriver.Chrome(options=laq,service=Service("chromedriver.exe"))

    return dir


a1 = test_shez()

a1.get("https://www.baidu.com")

#浏览器最小化
a1.minimize_window()
#浏览器最大化
a1.maximize_window()



a1.find_element(By.XPATH,"//*[@id='kw']").click()
a1.find_element(By.ID,"kw").click()
a1.find_element(By.LINK_TEXT,"立即执行").click()
#关闭当前标签页
a1.close()
#关闭浏览器
a1.quit()


a1.switch_to.frame("iframe")
a1.switch_to.parent_frame()
a1.switch_to.default_content()


