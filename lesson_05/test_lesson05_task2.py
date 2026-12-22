from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


def test_form_submission():
    driver = webdriver.Chrome()
    driver.get("https://httpbin.qa-territory.online/forms/post")
    assert "/forms/post" in driver.current_url
    name_field = driver.find_element(By.NAME, "custname")
    name_field.send_keys("Валерий")
    submit_button = driver.find_element(By.XPATH, "//button[text()='Submit']")
    submit_button.click()
    WebDriverWait(driver, 10).until(EC.url_contains("/forms/post/submitted"))
    assert "/forms/post/submitted" in driver.current_url
    driver.quit()
