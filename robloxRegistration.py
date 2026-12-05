
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import time

account_username= "MyS3cr3tPAssw0rd1TwoThree$"
account_password = "NoOneReally91233"

def register():
    if account_password == "" or account_password == "":
        print("Login-Credentials are empty, please check them!")
        return
    driver = webdriver.Chrome()
    wait = WebDriverWait(driver, 30)

    driver.get("https://www.roblox.com/de/CreateAccount")

    # Cookie-Banner ablehnen
    try:
        cookie = WebDriverWait(driver, 5).until(
            EC.element_to_be_clickable(
                (By.XPATH, "//button[contains(., 'Alle ablehnen')]")
            )
        )
        cookie.click()
    except TimeoutException:
        pass

    # Warten, bis die Dropdowns geladen sind
    wait.until(EC.presence_of_element_located( (By.CSS_SELECTOR, 'button[aria-label="Tag"]')))

    # Tag-Button erneut suchen und aufklappen
    tag = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[@role='combobox' and @aria-label='Tag']")))
    driver.execute_script("arguments[0].scrollIntoView({block:'center'});", tag)
    tag.click()
    print("Tag-Dropdown-Menu geöffnet!")

    # Tag 01 auswählen
    tag_option = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[.//span[normalize-space()='01']]")))
    tag_option.click()
    print("Tag 01 ausgewählt!")
    time.sleep(2)

    # Monat-Button suchen und aufklappen
    monat = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[@role='combobox' and @aria-label='Monat']")))
    driver.execute_script("arguments[0].scrollIntoView({block:'center'});", monat)
    monat.click()
    print("Monat-Dropdown-Menu geöffnet!")

    # Januar auswählen
    monat_option = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[.//span[normalize-space()='Januar']]")))
    monat_option.click()
    print("Monat 01 ausgewählt!")
    time.sleep(2)

    # Jahr-Button suchen und aufklappen
    jahr = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[@role='combobox' and @aria-label='Jahr']")))
    driver.execute_script("arguments[0].scrollIntoView({block:'center'});", jahr)
    jahr.click()
    
    # Jahr auswählen
    jahr_option = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[.//span[normalize-space()='1999']]")))
    jahr_option.click()
    print("Jahr 1999 ausgewählt!")
    time.sleep(2)

    # Username
    username = wait.until(EC.element_to_be_clickable((By.ID, "signup-username")))
    username.send_keys(account_username)

    # Weiter-Button finden
    weiter = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, 'button[aria-label="Weiter"]')))

    # Zum Button scrollen
    driver.execute_script("arguments[0].scrollIntoView({block:'center'});", weiter)

    # Warten bis er aktiviert ist
    wait.until(lambda d: weiter.is_displayed() and weiter.is_enabled())
    weiter.click()
    time.sleep(1)

    password = wait.until(EC.element_to_be_clickable((By.ID, "signup-v2-password")))
    password.send_keys(account_password)
    time.sleep(1)

    # Weiter-Button finden und zu ihm scrollen
    addPassword = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, 'button[aria-label="Passwort hinzufügen"]')))
    driver.execute_script("arguments[0].scrollIntoView({block:'center'});", addPassword)
    
    # Warten bis der Button sichtbar ist und er aktiv ist
    wait.until(lambda d: addPassword.is_displayed() and addPassword.is_enabled())
    
    addPassword.click()

    input("Enter zum Beenden...")
    driver.quit()

