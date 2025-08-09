from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

driver_path = "chromedriver.exe"

options = Options()
options.add_argument("--headless=new")
options.add_argument("--window-size=1920,1080")

service = Service(executable_path=driver_path)
driver = webdriver.Chrome(service=service, options=options)

driver.get("https://www.smart.md/smartphone?homepage_count")

data = driver.find_elements(By.CLASS_NAME, "custom_product_title")
price = driver.find_elements(By.CLASS_NAME, "custom_product_prices")


for x, y in zip(data, price):
    print(f"Product: {x.text}, Price: {y.text}")
driver.quit()
