import pytest
import os
from datetime import datetime

def pytest_configure(config):
    # Asegurar existencia del directorio de reportes
    if not os.path.exists('reports'):
        os.makedirs('reports')

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    # Captura automática al fallar un test
    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver")
        if driver:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            file_name = f"falla_{item.name}_{timestamp}.png"
            driver.save_screenshot(os.path.join("reports", file_name))