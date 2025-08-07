import time

from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service

service = Service(executable_path=ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

driver.get('https://demoqa.com/text-box')

#time.sleep(1)

full_name = driver.find_element('xpath' , '//input[@id = "userName"]')
mail = driver.find_element('xpath' , '//input[@id = "userEmail"]')
current_address = driver.find_element('xpath' , '//textarea[@id = "currentAddress"]')
permanent_address = driver.find_element('xpath' , '//textarea[@id = "permanentAddress"]')

full_name.clear()
full_name.send_keys('Ivan Ivanov')
mail.clear()
mail.send_keys('Ivanov@email.com')
current_address.clear()
current_address.send_keys('City Ivanovo, Ivano Ivanovicha street, building 14, apartment 322')
permanent_address.clear()
permanent_address.send_keys('City Ivanovo, Ivano Ivanovicha street, building 14, apartment 322')
print('Full name:' , full_name.get_attribute('value'), 'Email:' , mail.get_attribute('value'), 'Current Address:' , current_address.get_attribute('value'), 'Permanent Address:' , permanent_address.get_attribute('value') )
time.sleep(5)