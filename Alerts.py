import time

from selenium.webdriver.chrome.options import Options
from selenium import webdriver
from selenium.webdriver.support.expected_conditions import alert_is_present
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

chrome_options = Options()
chrome_options.add_argument("--window-size=1920,1080")
service = Service(executable_path=ChromeDriverManager().install())
driver = webdriver.Chrome(service=service, options=chrome_options)
wait = WebDriverWait(driver, 10, poll_frequency=1)

driver.get('https://demoqa.com/alerts')

button_1 = driver.find_element('xpath', '//button[@id = "alertButton"]')
button_2 = driver.find_element('xpath', '//button[@id = "timerAlertButton"]')
button_3 = driver.find_element('xpath', '//button[@id = "confirmButton"]')
button_4 = driver.find_element('xpath', '//button[@id = "promtButton"]')

wait.until(EC.element_to_be_clickable(button_1)).click()
alert = wait.until(alert_is_present())
print('alert 1:', alert.text)
alert.accept()

wait.until(EC.element_to_be_clickable(button_2)).click()
alert = wait.until(alert_is_present())
print('alert 2:', alert.text)
alert.accept()

wait.until(EC.element_to_be_clickable(button_3)).click()
alert = wait.until(alert_is_present())
print('alert 3:', alert.text)
alert.dismiss()

wait.until(EC.element_to_be_clickable(button_4)).click()
alert = wait.until(alert_is_present())
print('alert 4:', alert.text)
alert.send_keys('Stronk Python')
alert.accept()

wait.until_not(alert_is_present())
driver.save_screenshot('screenshot.png')
