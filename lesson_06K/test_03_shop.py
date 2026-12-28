from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


def test_shop():
    driver = webdriver.Firefox()
    driver.get("https://www.saucedemo.com/")
    user_name_field = driver.find_element(By.ID, "user-name")
    user_name_field.send_keys("standard_user")
    password_field = driver.find_element(By.ID, "password")
    password_field.send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.ID, "add-to-cart-sauce-labs-backpack"))
    ).click()
    driver.find_element(By.ID, "add-to-cart-sauce-labs-bolt-t-shirt").click()
    driver.find_element(By.ID, "add-to-cart-sauce-labs-onesie").click()
    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.ID, "checkout"))
    ).click()
    first_name_field = driver.find_element(By.ID, "first-name")
    first_name_field.send_keys("Иван")
    last_name_field = driver.find_element(By.ID, "last-name")
    last_name_field.send_keys("Петров")
    address_field = driver.find_element(By.ID, "postal-code")
    address_field.send_keys("123")
    driver.find_element(By.ID, "continue").click()
    total = (
        WebDriverWait(driver, 10)
        .until(EC.visibility_of_element_located(
            (By.CLASS_NAME, "summary_total_label")))
        .text
    )
    driver.quit()
    assert total == "Total: $58.29"
