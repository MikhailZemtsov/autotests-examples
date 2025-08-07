import os
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service

download_path = f"{os.getcwd()}\\Downloads"
chrome_options = webdriver.ChromeOptions()
prefs = {
    "download.default_directory" : download_path,
}
chrome_options.add_experimental_option('prefs', prefs)
service = Service(executable_path=ChromeDriverManager().install())
driver = webdriver.Chrome(service=service, options=chrome_options)

driver.get('https://the-internet.herokuapp.com/download')

downloads = len(driver.find_elements('xpath' , '//a[contains(@href , "download")]'))
print(downloads)

for i in range(1, downloads+1):
    driver.find_element('xpath' , f'(//a[contains(@href , "download")])[{i}]').click()
