from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
import time

driver=webdriver.Chrome()
driver.get("https://www.indiacode.nic.in/")

wait=WebDriverWait(driver,10)

try:
    input_element=driver.find_element(By.ID,"tequery")
    input_element.clear()
    input_element.send_keys("finance laws")

    search_element=driver.find_element(By.ID,"btngo")
    search_element.click()

    view_link=driver.find_element(By.PARTIAL_LINK_TEXT,"View")
    view_link.click()

    time.sleep(5)

finally:
    driver.quit()