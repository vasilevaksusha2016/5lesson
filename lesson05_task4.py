from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Firefox()
driver.get("http://the-internet.herokuapp.com/login")

username_input = driver.find_element(By.NAME, "username")
username_input.send_keys("tomsmith")

password_input = driver.find_element(By.NAME, "password")
password_input.send_keys("SuperSecretPassword!")

login_input = driver.find_element(By.CLASS_NAME, "radius")
login_input.click()

info = driver.find_element(By.ID, "flash-messages").text
print(info)

driver.quit()
