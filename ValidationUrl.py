
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service

service = Service(executable_path=ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)
driver.get("https://stepik.org/catalog")
print("Page title:", driver.title)
driver.get("https://www.wikipedia.org/")
print("Page title:", driver.title)
driver.back()
assert driver.current_url == "https://stepik.org/catalog" , "Неверный Url"
driver.refresh()
print("Page Url", driver.current_url)
driver.forward()
assert driver.current_url == "https://www.wikipedia.org/", "Неверный Url"


