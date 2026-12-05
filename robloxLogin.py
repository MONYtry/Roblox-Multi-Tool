
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import time
account_username = ""
account_password = ""  

def login():
    if account_password == "" or account_password == "":
        print("Login-Credentials are empty, please check them!")
        return
    
    driver = webdriver.Chrome()
    wait = WebDriverWait(driver, 30)

    driver.get("https://www.roblox.com/de/login")

    # Cookie-Banner
    try:
        cookie = WebDriverWait(driver, 5).until(
            EC.element_to_be_clickable(
                (By.XPATH, "//button[contains(., 'Alle ablehnen')]")
            )
        )
        cookie.click()
    except TimeoutException:
        pass

    # Username
    username_field = wait.until(EC.element_to_be_clickable((By.ID, "login-username")))
    username_field.send_keys(account_username)

    # Passwort
    password_field = wait.until(EC.element_to_be_clickable((By.ID, "login-password")))
    password_field.send_keys(account_password)

    time.sleep(1)

    # Anmelden
    login_button = wait.until(EC.presence_of_element_located((By.ID, "login-button")))
    driver.execute_script("arguments[0].scrollIntoView({block:'center'});",login_button)
    wait.until(lambda d: login_button.is_displayed() and login_button.is_enabled())

    login_button.click()

    print("Login-Button geklickt!")
    input("Enter zum Beenden...")
    driver.quit()
