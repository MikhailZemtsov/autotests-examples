import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options

options = Options()
service = Service(executable_path=ChromeDriverManager().install())
driver = webdriver.Chrome(service=service, options=options )

driver.get('https://demo.automationtesting.in/Frames.html')

driver.switch_to.frame('singleframe')
#driver.switch_to.frame(0)

driver.find_element('xpath' , '//input[@type = "text"]').send_keys('PEPE')
driver.save_screenshot('pepe.png')
driver.switch_to.default_content()
#driver.switch_to.parent_frame()
