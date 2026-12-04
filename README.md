# Proyecto de Automation testing

## Descripción

Este proyecto consiste en el desarrollo de un framework de automatización de pruebas utilizando Python, Pytest y Selenium WebDriver para pruebas de interfaz de usuario (UI), y Requests para pruebas de API.

El objetivo es automatizar distintos escenarios de prueba, validar el comportamiento de una aplicación y generar reportes de ejecución.

## Tecnologías utilizadas

- Python
- Pytest
- Selenium WebDriver
- Requests
- Pytest HTML
- Git y GitHub
- Page Object Model (POM)

## Estructura del proyecto

```text
proyecto-final-automation-testing/
│
├── pages/
├── tests/
│   ├── ui/
│   └── api/
├── data/
├── utils/
├── screenshots/
├── reports/
├── conftest.py
├── pytest.ini
├── requirements.txt
└── README.md
```

## Instalación

1. Clonar el repositorio:

```bash
git clone https://github.com/IsisTinti/final-AutomationTesting.git
```

2. Ingresar a la carpeta:

```bash
cd proyecto-final-automation-testing
```

3. Crear un entorno virtual:

```bash
python -m venv .venv
```

4. Activar el entorno virtual en Windows:

```powershell
.venv\Scripts\Activate.ps1
```

5. Instalar las dependencias:

```bash
python -m pip install -r requirements.txt
```

## Ejecución de pruebas

Ejecutar todas las pruebas:

```bash
python -m pytest
```

Ejecutar solamente las pruebas de UI:

```bash
python -m pytest tests/ui
```

Ejecutar solamente las pruebas de API:

```bash
python -m pytest tests/api
```

Generar reporte HTML:

```bash
python -m pytest --html=reports/report.html --self-contained-html
```

## Funcionalidades implementadas

- Automatización de pruebas de UI con Selenium.
- Automatización de pruebas API con Requests.
- Patrón de diseño Page Object Model.
- Parametrización mediante archivos JSON.
- Validación de escenarios positivos y negativos.
- Screenshots automáticos cuando una prueba falla.
- Logging de las ejecuciones.
- Generación de reportes HTML.

## Aplicaciones utilizadas para las pruebas

- SauceDemo: https://www.saucedemo.com/
- JSONPlaceholder: https://jsonplaceholder.typicode.com/

## Autor

Proyecto desarrollado por Isis Tinti como entrega final de un curso de QA Automation. :)
