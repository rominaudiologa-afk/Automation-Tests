# Pre-entrega: Automatización de Pruebas con Selenium y Pytest

Este repositorio contiene la pre-entrega del curso de Automatización de Testing. El proyecto consiste en una suite de pruebas para el sitio [SauceDemo](https://www.saucedemo.com/) utilizando Python y Selenium.

## Descripción del Proyecto
El objetivo principal fue aplicar los conocimientos básicos de Selenium WebDriver, gestionando la navegación, interacción con elementos y validaciones básicas en un entorno de pruebas controlado.

## Estructura del Proyecto
La organización sigue la estructura solicitada para el curso:

PRE-ENTREGA-AUTOMATION-TESTING/
├── reports/                 # Reportes HTML y capturas de fallos
├── tests/                   # Suite de pruebas automatizadas
│   ├── __init__.py
│   └── test_saucedemo.py
├── utils/                   # Funciones de soporte
│   ├── __init__.py
│   ├── driver_setup.py
│   └── helpers.py
├── conftest.py              # Configuración global de Pytest
└── README.md                # Documentación del proyecto

## Requisitos previos
* Python 3.7+
* Dependencias:
```bash
pip install selenium pytest pytest-html webdriver-manager
```
## Ejecución

Para correr las pruebas y ver los resultados en la terminal:

```bash
pytest -v -s

```
Para generar un reporte HTML en la carpeta de reportes para revisión:

```bash
pytest --html=reports/reporte.html --self-contained-html
```

## Pruebas incluidas

La suite cubre los siguientes escenarios:

1. **Login**: Verificación de acceso exitoso con usuario standar.
2. **Inventario**: Validación de carga de elementos del catálogo.
3. **Carrito**: Flujo de añadir producto y verificar el contador


## Detalles técnicos

* **Estructura**: El proyecto está dividido en módulos para facilitar la lectura, con los tests separados de la configuración del driver.
* **Gestión de drivers**: El proyecto utiliza `webdriver-manager` para gestionar las versiones del driver automáticamente.

---

**Autor:** Romina Paola Benítez

**Contexto:** Pre-entrega curso de Automatización de Testing.