
# Framework de Automatización de Pruebas QA

## 1. Descripción del proyecto

Este proyecto consiste en el desarrollo de un framework de automatización de pruebas utilizando Python.

El objetivo es validar el funcionamiento de una aplicación web y de una API mediante pruebas automatizadas, identificar posibles errores y generar reportes que permitan analizar los resultados de las ejecuciones.

El framework combina pruebas de interfaz de usuario (UI) y pruebas de API, aplicando buenas prácticas de organización y mantenimiento del código.

## 2. Tecnologías utilizadas

- **Python:** lenguaje de programación.
- **Pytest:** framework para la ejecución y organización de pruebas.
- **Selenium WebDriver:** automatización de pruebas de interfaz de usuario.
- **Requests:** ejecución de solicitudes HTTP para pruebas de API.
- **pytest-html:** generación de reportes HTML.
- **Git y GitHub:** control de versiones y almacenamiento del proyecto.

## 3. Estructura del proyecto

```text
final-AutomationTesting/
│
├── pages/
│   ├── base_page.py
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
│
├── tests/
│   ├── ui/
│   │   ├── test_browser.py
│   │   ├── test_login.py
│   │   ├── test_inventory.py
│   │   └── test_checkout.py
│   │
│   └── api/
│       └── test_posts.py
│
├── data/
│   └── login_data.json
│
├── utils/
│   └── logger.py
│
├── reports/
├── screenshots/
├── conftest.py
├── pytest.ini
├── requirements.txt
└── README.md
```

## 4. Pruebas automatizadas

### 4.1 Pruebas de interfaz de usuario (UI)

Se utiliza Selenium WebDriver junto con el patrón de diseño Page Object Model (POM), separando los elementos y acciones de las páginas de los casos de prueba.

Los escenarios implementados incluyen:

- Navegación y apertura del navegador.
- Inicio de sesión exitoso.
- Inicio de sesión con credenciales incorrectas.
- Validación de usuario bloqueado.
- Agregar productos al carrito.
- Eliminar productos del carrito.
- Completar el proceso de compra.

### 4.2 Pruebas de API

Se utiliza la biblioteca Requests para realizar solicitudes HTTP a una API pública.

Los escenarios implementados incluyen:

- **GET:** obtener información de una publicación.
- **POST:** crear una nueva publicación.
- **DELETE:** eliminar una publicación.

Se validan los códigos de estado HTTP y los datos devueltos en las respuestas.

**Nota:** JSONPlaceholder simula las operaciones de escritura. Las solicitudes POST y DELETE no modifican permanentemente sus datos.

## 5. Datos de prueba

Los datos de los escenarios negativos de inicio de sesión se almacenan externamente en un archivo JSON.

Se utiliza la parametrización de Pytest para ejecutar diferentes escenarios utilizando un mismo caso de prueba.

## 6. Registro de actividad y capturas de pantalla

El framework incorpora un sistema de logging para registrar información sobre las ejecuciones.

También cuenta con capturas de pantalla automáticas cuando una prueba de interfaz de usuario falla.

Las capturas incluyen:
- Nombre del caso de prueba.
- Fecha y hora de ejecución.

Los registros se almacenan en `reports/automation.log` y las capturas en la carpeta `screenshots/`.

## 7. Reportes HTML

Se utiliza pytest-html para generar reportes visuales de las ejecuciones.

Para generar un reporte, ejecutar:

```bash
python -m pytest --html=reports/report.html --self-contained-html
```

El reporte permite consultar:
- Cantidad de pruebas ejecutadas.
- Estado de cada prueba (aprobada o fallida).
- Duración de las ejecuciones.
- Detalles de los errores.

El archivo generado se encuentra en `reports/report.html`.

## 8. Instalación y configuración

### 8.1 Clonar el repositorio

```bash
git clone https://github.com/IsisTinti/final-AutomationTesting.git
```

Ingresar a la carpeta del proyecto:

```bash
cd final-AutomationTesting
```

### 8.2 Crear el entorno virtual

```bash
python -m venv .venv
```

### 8.3 Activar el entorno virtual

En Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 8.4 Instalar las dependencias

```bash
pip install -r requirements.txt
```

## 9. Ejecución de las pruebas

Ejecutar todos los casos de prueba:

```bash
python -m pytest -v
```

Ejecutar únicamente las pruebas de interfaz de usuario:

```bash
python -m pytest tests/ui -v
```

Ejecutar únicamente las pruebas de API:

```bash
python -m pytest tests/api -v
```

Generar un reporte HTML:

```bash
python -m pytest --html=reports/report.html --self-contained-html
```

## 10. Entornos de prueba

- **Aplicación web:** SauceDemo (https://www.saucedemo.com/)
- **API:** JSONPlaceholder (https://jsonplaceholder.typicode.com/)

## 11. Autor

Proyecto desarrollado por isis tinti como trabajo final de formación en QA Automation.
