from gitflic_cookies import SESSION_1, SESSION_2
from selenium import webdriver

USER_1 = "login1"
USER_2 = "login2"


def test_session_storage_auth():
    driver = webdriver.Chrome()
    driver.get("https://gitflic.ru/")
    driver.add_cookie({
        "name": "SESSION",
        "value": SESSION_1,
        "domain": "gitflic.ru",
    })
    driver.refresh()
    driver.get(f"https://gitflic.ru/user/{USER_1}")
    url_1 = driver.current_url
    driver.delete_all_cookies()
    driver.add_cookie({
        "name": "SESSION",
        "value": SESSION_2,
        "domain": "gitflic.ru",
    })
    driver.refresh()
    driver.get(f"https://gitflic.ru/user/{USER_2}")
    url_2 = driver.current_url
    assert url_1 != url_2
    driver.quit()
