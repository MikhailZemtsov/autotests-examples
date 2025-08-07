import time
import os
import pickle
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

chrome_options = Options()
chrome_options.add_argument("--window-size=1920,1080")
chrome_options.add_argument("--disable-blink-features=AutomationControlled")
chrome_options.add_argument('--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36')
service = Service(executable_path=ChromeDriverManager().install())
driver = webdriver.Chrome(service=service, options=chrome_options)
wait = WebDriverWait(driver, 10, poll_frequency=1)

driver.get('https://www.ozon.ru/')

wait.until(EC.element_to_be_clickable(('xpath' , '//input[@type="text"]'))).send_keys('попкорница')
wait.until(EC.element_to_be_clickable(('xpath' , '//button[@type="submit"]'))).click()
wait.until(EC.element_to_be_clickable(('xpath' , '(//button[@class="b25_3_1-a0 b25_3_1-b5 b25_3_1-a4"])[3]'))).click()
driver.get('https://www.ozon.ru/cart')
pickle.dump(driver.get_cookies(), open(os.getcwd() +'//Cookies//Cokies_homework.pkl', 'wb'))
driver.delete_all_cookies()
driver.refresh()
time.sleep(5)
cookies = pickle.load(open(os.getcwd() + '//Cookies//Cokies_homework.pkl', 'rb'))

for cookie in cookies:
    driver.add_cookie(cookie)
driver.refresh()
time.sleep(5)