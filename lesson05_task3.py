from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

driver = webdriver.Firefox()
driver.get("http://the-internet.herokuapp.com/inputs")

text_input = driver.find_element(By.CSS_SELECTOR, "input[type='number']")
text_input.send_keys("Sky")
text_input.clear()

text_input.send_keys("Pro")
text_input.send_keys(Keys.RETURN)

driver.quit()
