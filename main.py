from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.edge.service import Service
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

import time

Service = Service("msedgedriver.exe")
driver = webdriver.Edge(service=Service)



driver.get("https://www.saucedemo.com/")
driver.maximize_window()

webdriver_wait = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, "//input[@placeholder='Username']")))

username_input= driver.find_element(By.XPATH, "//input[@placeholder='Username']")
username_input.send_keys("standard_user")

password_input= driver.find_element(By.XPATH, "//input[contains(@name,'password')]")
password_input.send_keys("secret_sauce")

boton_login= driver.find_element(By.XPATH, "//input[@id='login-button']")
boton_login.click()


webdriver_wait = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, "//div[contains(text(), 'Sauce Labs Backpack')]/../../..//button")))


boton_agregar= driver.find_element(By.XPATH, "//div[contains(text(), 'Sauce Labs Backpack')]/../../..//button")
boton_agregar.click() 

webdriver_wait = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, "//div[contains(text(), 'Sauce Labs Bolt T-Shirt')]/../../..//button")))

boton_agregar= driver.find_element(By.XPATH,"//div[contains(text(), 'Sauce Labs Bolt T-Shirt')]/../../..//button")
boton_agregar.click() 

webdriver_wait = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, "//div[contains(text(), 'Bike')]/../../..//button")))

boton_agregar= driver.find_element(By.XPATH,"//div[contains(text(), 'Bike')]/../../..//button")
boton_agregar.click() 

# Esperar al carrito
webdriver_wait = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, "//a[@class='shopping_cart_link']")))

boton_carrito = driver.find_element(By.XPATH, "//a[@class='shopping_cart_link']")
boton_carrito.click()

time.sleep(10)