import time
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

service = Service(executable_path=ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)
wait = WebDriverWait(driver, 30, poll_frequency=1)

driver.get('https://omayo.blogspot.com/')

Text_invisible = ('xpath' , "//div[@id = 'deletesuccess']")
Text_visible = ('xpath' , "//div[@id = 'delayedText']")
Button_enable = ('xpath', "//input[@id = 'timerButton']")
Button_switch = ('xpath' , "//button[@id = 'myBtn']")

try:
    wait.until(EC.invisibility_of_element_located((Text_invisible)), message = 'text 1 is visible')
    print('Text 1 is invisible')
    wait.until(EC.visibility_of_element_located((Text_visible)), message = 'text 2 is invisible' )
    print('text 2 is visible')
    wait.until(EC.element_to_be_clickable((Button_enable)), message = "Button unclickable")
    print('Button clickable')
    driver.find_element('xpath' , "//button[contains(text(), 'Try it')]").click()
    wait.until_not(EC.element_to_be_clickable((Button_switch)), message = "Button clickable")
    print('button unclickable')
except Exception as e:
    print(f"\nОШИБКА: {e}")