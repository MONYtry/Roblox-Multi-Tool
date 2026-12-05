
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import time

password = "MyS3cr3tPAssw0rd1TwoThree$"
username = "NoOneReally91233"

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 30)

driver.get("https://www.roblox.com/de/CreateAccount")

# Warten, bis die Dropdowns geladen sind
wait.until(
    EC.presence_of_element_located(
        (By.CSS_SELECTOR, 'button[aria-label="Tag"]')
    )
)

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


# Tag-Button erneut suchen
tag = wait.until(
    EC.element_to_be_clickable(
        (By.XPATH, "//button[@role='combobox' and @aria-label='Tag']")
    )
)

driver.execute_script(
    "arguments[0].scrollIntoView({block:'center'});", tag
)
tag.click()


# Tag 01 auswählen
tag_option = wait.until(
    EC.element_to_be_clickable(
        (By.XPATH, "//button[.//span[normalize-space()='01']]")
    )
)
tag_option.click()

print("Tag 01 ausgewählt!")

time.sleep(2)


monat = wait.until(
    EC.element_to_be_clickable(
        (By.XPATH, "//button[@role='combobox' and @aria-label='Monat']")
    )
)

driver.execute_script(
    "arguments[0].scrollIntoView({block:'center'});", monat
)
monat.click()

monat_option = wait.until(
    EC.element_to_be_clickable(
        (By.XPATH, "//button[.//span[normalize-space()='Januar']]")
    )
)
monat_option.click()
print("Monat 01 ausgewählt!")

time.sleep(2)


jahr = wait.until(
    EC.element_to_be_clickable(
        (By.XPATH, "//button[@role='combobox' and @aria-label='Jahr']")
    )
)

driver.execute_script(
    "arguments[0].scrollIntoView({block:'center'});", jahr
)
jahr.click()

jahr_option = wait.until(
    EC.element_to_be_clickable(
        (By.XPATH, "//button[.//span[normalize-space()='1999']]")
    )
)
jahr_option.click()
print("Jahr 1999 ausgewählt!")


time.sleep(2)

# Username
username = wait.until(
    EC.element_to_be_clickable((By.ID, "signup-username"))
)
username.send_keys(username)

# Weiter-Button finden
weiter = wait.until(
    EC.presence_of_element_located(
        (By.CSS_SELECTOR, 'button[aria-label="Weiter"]')
    )
)

# Zum Button scrollen
driver.execute_script(
    "arguments[0].scrollIntoView({block:'center'});", weiter
)

# Warten bis er aktiviert ist
wait.until(
    lambda d: weiter.is_displayed() and weiter.is_enabled()
)

weiter.click()

time.sleep(1)
password = wait.until(
    EC.element_to_be_clickable((By.ID, "signup-v2-password"))
)
password.send_keys(password)

time.sleep(1)

# Weiter-Button finden
addPassword = wait.until(
    EC.presence_of_element_located(
        (By.CSS_SELECTOR, 'button[aria-label="Passwort hinzufügen"]')
    )
)

# Zum Button scrollen
driver.execute_script(
    "arguments[0].scrollIntoView({block:'center'});", addPassword
)

# Warten, bis er aktiviert ist
wait.until(
    lambda d: addPassword.is_displayed() and addPassword.is_enabled()
)
addPassword.click()

input("Enter zum Beenden...")
driver.quit()

