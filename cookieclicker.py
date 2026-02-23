from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
import time

link="https://orteil.dashnet.org/cookieclicker/"

driver=webdriver.Chrome()
driver.get(link)

cookie_id="bigCookie"
cookies="cookies"
product_price_prefix="productPrice"
product_prefix="product"


WebDriverWait(driver,5).until(
    EC.presence_of_element_located((By.XPATH,"//*[contains(text(),'English')]"))
)

language=driver.find_element(By.XPATH,"//*[contains(text(),'English')]")
language.click()

WebDriverWait(driver,5).until(
    EC.presence_of_element_located((By.ID,cookie_id))
)
cookie=driver.find_element(By.ID,cookie_id)

while True:
    cookie.click()

    cookie_count=driver.find_element(By.ID,cookies).text.split(" ")[0]
    cookie_count=cookie_count.replace(",","")
    cookie_count=int(cookie_count)

    print(f'Cookie Count:{cookie_count}')

    for i in range(4):
        product_price=driver.find_element(By.ID,product_price_prefix+str(i)).text
        product_price=product_price.replace(",","")
        if not product_price.isdigit():
            continue
        product_price=int(product_price)

        if cookie_count>=product_price:
            product=driver.find_element(By.ID,product_prefix+str(i))
            product.click()
            break
            

