import time

from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service

service = Service(executable_path=ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)
chrome_options = webdriver.ChromeOptions()     #создание обьекта options
chrome_options.page_load_strategy = 'eager'

driver.get('https://the-internet.herokuapp.com/status_codes')

buttons = len(driver.find_elements('xpath' , '//a[contains(@href , "status_codes")]'))
print(buttons)
for i in range(1, buttons +1):
    driver.find_element('xpath' , f'(//a[contains(@href , "status_codes")])[{i}]').click()
    time.sleep(1)
    driver.back()