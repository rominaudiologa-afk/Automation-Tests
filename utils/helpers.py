from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def esperar_elemento(driver, selector, tiempo=10):
    element = WebDriverWait(driver, tiempo).until(
        EC.presence_of_element_located(selector)
    )
    return element

def validar_texto(driver, by, value, texto_esperado):
    elemento = driver.find_element(by, value)
    assert elemento.text == texto_esperado