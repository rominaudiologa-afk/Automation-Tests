import pytest
from selenium.webdriver.common.by import By
from utils.driver_setup import get_driver
from utils.helpers import esperar_elemento, validar_texto

@pytest.fixture
def driver():
    navegador = get_driver()
    navegador.implicitly_wait(10)
    yield navegador 
    navegador.quit()

# CASO 1: Login
def test_login_exitoso(driver):
    driver.get("https://www.saucedemo.com/")
    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()
    
    assert "inventory.html" in driver.current_url
    print("Test 1: Login completado")

# CASO 2: Inventario
def test_ver_productos(driver):
    driver.get("https://www.saucedemo.com/")
    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()
    
    esperar_elemento(driver, (By.CLASS_NAME, "inventory_list"))
    
    productos = driver.find_elements(By.CLASS_NAME, "inventory_item")
    assert len(productos) > 0
    print(f"Test 2: Se encontraron {len(productos)} productos")

# CASO 3: Carrito (Repetimos login y usamos helper de validación)
def test_agregar_y_validar_carrito(driver):
    driver.get("https://www.saucedemo.com/")
    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()
    driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()
    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
    
    validar_texto(driver, By.CLASS_NAME, "inventory_item_name", "Sauce Labs Backpack")
    
    driver.save_screenshot("reports/evidencia_carrito.png")
    print("Test 3: Producto validado en carrito")