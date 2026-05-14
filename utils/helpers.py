import os
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

def is_element_visible(driver, by, value, timeout=10):
    try:
        WebDriverWait(driver, timeout).until(EC.visibility_of_element_located((by, value)))
        return True
    except TimeoutException:
        return False

def perform_login(driver, username="standard_user", password="secret_sauce"):
    driver.get("https://www.saucedemo.com/")
    
    # Login
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.ID, "user-name"))).send_keys(username)
    driver.find_element(By.ID, "password").send_keys(password)
    driver.find_element(By.ID, "login-button").click()
    
    # Validar redirección
    WebDriverWait(driver, 10).until(EC.url_contains("inventory.html"))

def get_cart_count(driver):
    try:
        badge = WebDriverWait(driver, 2).until(
            EC.visibility_of_element_located((By.CLASS_NAME, "shopping_cart_badge"))
        )
        return int(badge.text)
    except TimeoutException:
        return 0

def save_screenshot(driver, name):
    """Guarda capturas de error en la carpeta /reports."""
    try:
        os.makedirs("reports", exist_ok=True)
        driver.save_screenshot(os.path.join("reports", name))
    except Exception as e:
        print(f"No se pudo guardar la captura: {e}")