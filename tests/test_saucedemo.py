import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from utils.driver_setup import get_driver
from utils.helpers import perform_login, is_element_visible

@pytest.fixture
def driver():
    navegador = get_driver()
    yield navegador 
    navegador.quit()

# CASO 1: Login
def test_login_exitoso(driver):
    perform_login(driver, "standard_user", "secret_sauce")
    
    assert driver.title == "Swag Labs"
    
    # Validar acceso a inventario
    titulo = WebDriverWait(driver, 5).until(
        EC.visibility_of_element_located((By.CLASS_NAME, "title"))
    ).text
    assert titulo == "Products"

# CASO 2: Inventario
def test_navegacion_inventario(driver):
    perform_login(driver)
    
    # Validar UI
    assert is_element_visible(driver, By.ID, "react-burger-menu-btn")
    assert is_element_visible(driver, By.CLASS_NAME, "product_sort_container")
    
    # Validar catálogo no vacío
    productos = WebDriverWait(driver, 10).until(
        EC.presence_of_all_elements_located((By.CLASS_NAME, "inventory_item"))
    )
    assert len(productos) > 0
    
    nombre = productos[0].find_element(By.CLASS_NAME, "inventory_item_name").text
    print(f"Test 2 OK: Producto destacado '{nombre}'")

# CASO 3: Interacción con carrito
def test_interaccion_carrito(driver):
    perform_login(driver)
    
    # Agregar mochila
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.ID, "add-to-cart-sauce-labs-backpack"))
    ).click()
    
    # Validar badge
    badge = WebDriverWait(driver, 5).until(
        EC.visibility_of_element_located((By.CLASS_NAME, "shopping_cart_badge"))
    )
    assert badge.text == "1"
    
    # Validar E2E en carrito
    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
    nombre_carrito = WebDriverWait(driver, 5).until(
        EC.visibility_of_element_located((By.CLASS_NAME, "inventory_item_name"))
    ).text
    assert nombre_carrito == "Sauce Labs Backpack"

# CASO 4: Negativo - Login inválido
def test_login_credenciales_invalidas(driver):
    driver.get("https://www.saucedemo.com/")
    
    driver.find_element(By.ID, "user-name").send_keys("invalid_user")
    driver.find_element(By.ID, "password").send_keys("invalid_password")
    driver.find_element(By.ID, "login-button").click()
    
    # Validar mensaje de error
    error = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "[data-test='error']"))
    )
    assert "Username and password do not match" in error.text

# CASO 5: Logout
def test_logout(driver):
    perform_login(driver)
    
    driver.find_element(By.ID, "react-burger-menu-btn").click()
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.ID, "logout_sidebar_link"))
    ).click()
    
    # Validar redirección al login
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "login-button"))
    )
    assert driver.current_url == "https://www.saucedemo.com/"