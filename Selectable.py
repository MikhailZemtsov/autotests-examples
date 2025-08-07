import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service

chrome_options = Options()
chrome_options.add_argument("--window-size=1920,1080")
service = Service(executable_path=ChromeDriverManager().install())
driver = webdriver.Chrome(service=service, options=chrome_options)

driver.get('https://demoqa.com/selectable')

driver.find_element('xpath' , '//a[@id = "demo-tab-grid"]').click()
time.sleep(2)

selectables = driver.find_elements('xpath', "//li[contains(@class , 'list-group-item')]")
SELECTABLES_COUNT = len(driver.find_elements('xpath' , "//li[contains(@class , 'list-group-item')]"))
print(SELECTABLES_COUNT)
USELESS_SELECTABLE = SELECTABLES_COUNT - 9

SELECTABLE = {}
for i in range(USELESS_SELECTABLE , SELECTABLES_COUNT):
    SELECTABLE[i] = selectables[i]
    print(f'Класс {i-3} элемента до кликов',SELECTABLE[i].get_attribute('class'))
    SELECTABLE[i].click()


for i in range(USELESS_SELECTABLE , SELECTABLES_COUNT):
    print(f'Класс {i-3} элемента после кликов',SELECTABLE[i].get_attribute('class'))
    assert 'active'  in SELECTABLE[i].get_attribute('class')
    SELECTABLE[i].click()
    assert 'active' not in SELECTABLE[i].get_attribute('class')