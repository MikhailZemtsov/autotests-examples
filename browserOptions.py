import time

from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options


chrome_options = Options()
#chrome_options.page_load_strategy = 'normal'    у
chrome_options.page_load_strategy = 'eager'
#chrome_options.page_load_strategy = 'none'
#chrome_options.add_argument('--headless')
#chrome_options.add_argument('--incognito')
#chrome_options.add_argument('--ignore-certificate-errors')
chrome_options.add_argument('--window-size=700,700')
#chrome_options.add_argument('--disable-cache')
service = Service(executable_path=ChromeDriverManager().install())
driver = webdriver.Chrome(service=service, options=chrome_options)

#driver.set_window_size(1024, 768)

driver.get('https://whatismyipaddress.com/')

time.sleep(5)
