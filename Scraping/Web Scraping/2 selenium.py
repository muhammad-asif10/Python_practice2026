from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

driver = webdriver.Chrome()  # chromedriver path if needed
driver.get("https://www.linkedin.com/login")

time.sleep(2)

# Login
driver.find_element(By.ID, "username").send_keys("asifamjad724@gamil.com")
driver.find_element(By.ID, "password").send_keys("Sigma@1820")
driver.find_element(By.XPATH, "//button[@type='submit']").click()

time.sleep(5)

# Search Data Science
search_box = driver.find_element(By.XPATH, "//input[contains(@placeholder,'Search')]")
search_box.send_keys("Data Science")
search_box.send_keys(Keys.RETURN)

time.sleep(10)