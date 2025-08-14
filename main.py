from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException
import time
chrome_option=webdriver.ChromeOptions()
chrome_option.add_experimental_option("detach",True)
driver=webdriver.Chrome(options=chrome_option)
driver.get("https://ozh.github.io/cookieclicker/")
time.sleep(5)
try:
    language=driver.find_element(By.ID,"langSelect-EN")
    language.click()
except NoSuchElementException:
    print("language selection not found")
time.sleep(2)

button = driver.find_element(By.ID, "bigCookie")
wait_time=5
timeout=time.time()+wait_time
five_min=time.time()+5*60
product=[f"product{i}" for i in range(17,-1,-1)]
while True:
    button.click()
    if time.time()>timeout:
        try:
            cookies=driver.find_element(By.ID,"cookies")
            count=int(cookies.text.split(" ")[0].strip())
            products=driver.find_elements(by=By.CSS_SELECTOR,value="div[id^='product']")
            base_item=None
            for i in products:
                if "enabled" in i.get_attribute("class"):
                    base_item=i
                    break
            if base_item:
                base_item.click()
                print(f"Bought item: {base_item.get_attribute('id')}")
            timeout=time.time()+wait_time
        except (NoSuchElementException, ValueError):
            print("Couldn't find cookie count or items")
    if time.time()>five_min:
        try:
            cookies = driver.find_element(By.ID, "cookies")
            count = int(cookies.text.split(" ")[0].strip())
            print(f"final result : {count}")
        except NoSuchElementException:
            print("Couldn't get final cookie count")
        break