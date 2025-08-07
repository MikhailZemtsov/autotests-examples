import time
import os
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

AVITO_HELP_LOCATOR = ('xpath' , '//a[@href="//support.avito.ru"]')
OZON_1RUB_LOCATOR = ('xpath' , '//a[@href="https://www.ozon.ru/highlight/ozon-bank-1332387/"]')
HYPERSKILL_RESET_LOCATOR = ('xpath', '//button[@class="btn btn-link"]')

driver.get('https://hyperskill.org/login')

driver.switch_to.new_window('tab')
driver.get('https://www.avito.ru/')

driver.switch_to.new_window('tab')
driver.get('https://www.ozon.ru/')

tabs = driver.window_handles
print(tabs)
driver.switch_to.window(tabs[0])
wait.until(EC.element_to_be_clickable(HYPERSKILL_RESET_LOCATOR)).click()
driver.save_screenshot('HYPERSKILL.png')

driver.switch_to.window(tabs[1])
wait.until(EC.element_to_be_clickable(AVITO_HELP_LOCATOR)).click()
driver.save_screenshot('AVITO_HELP.png')

driver.switch_to.window(tabs[2])
wait.until(EC.element_to_be_clickable(OZON_1RUB_LOCATOR)).click()
driver.save_screenshot('OZON_1RUB.png')
