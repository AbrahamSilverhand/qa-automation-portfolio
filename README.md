# 🧪 QA Automation & Manual Testing Portfolio

![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Playwright](https://img.shields.io/badge/Playwright-E2E%20Testing-2EAD33?style=for-the-badge&logo=playwright&logoColor=white)
![Pytest](https://img.shields.io/badge/Pytest-Test%20Runner-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white)
![Postman](https://img.shields.io/badge/Postman-API%20Testing-FF6C37?style=for-the-badge&logo=postman&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub%20Actions-CI%2FCD-2088FF?style=for-the-badge&logo=githubactions&logoColor=white)

Portafolio profesional de **Quality Assurance (QA Manual & QA Automation)** diseñado bajo buenas prácticas de ingeniería de pruebas: arquitectura desacoplada con **Page Object Model (POM)**, automatización de contratos **REST API**, documentación formal de casos y defectos, e integración continua mediante **GitHub Actions**.

---

## 📦 Módulos del Portafolio

### 1. Automatización E2E Web (`e2e-playwright/`)
Suite automatizada en **Python + Playwright + Pytest** contra [SauceDemo](https://www.saucedemo.com/) aplicando el patrón **Page Object Model (POM)** y fixtures reutilizables en `conftest.py`.

Cobertura automatizada en `tests/test_saucedemo.py`:
- **Login exitoso:** Autenticación con `standard_user` y validación de redirección al inventario (`/inventory.html`).
- **Login fallido:** Validación del mensaje de error frente a credenciales inválidas.
- **Gestión de carrito:** Agregado y eliminación de productos verificando la actualización dinámica del badge del carrito.
- **Checkout E2E completo:** Flujo completo desde selección de producto hasta confirmación final de la orden.

### 2. Pruebas de API REST (`api-postman/`)
Colección Postman (schema `v2.1.0`) apuntando a [Restful-Booker](https://restful-booker.herokuapp.com) con encadenamiento automático de variables de colección (`authToken`, `bookingId`) y aserciones `pm.test`:
- `POST /auth` — Generación y guardado de token de autenticación.
- `POST /booking` — Creación de reserva y captura de `bookingid`.
- `GET /booking/:id` — Validación de contrato JSON y persistencia.
- `PUT /booking/:id` — Actualización autenticada de la reserva.
- `DELETE /booking/:id` — Eliminación autenticada del recurso.

Cada request valida códigos HTTP esperados (`200`/`201`), estructura del payload y tiempo de respuesta menor a `2000ms`.

### 3. Documentación QA Manual (`docs/`)
- [`docs/test-cases.md`](docs/test-cases.md): Matriz con 10 casos de prueba funcionales y de API (ID, Módulo, Título, Precondiciones, Pasos, Resultado Esperado y Prioridad).
- [`docs/bug-report.md`](docs/bug-report.md): 2 reportes de defectos detallados y reproducibles (frontend y API) con severidad, prioridad y análisis técnico.

### 4. Integración Continua (`.github/workflows/qa-ci.yml`)
Pipeline automatizado en **GitHub Actions** que se dispara en cada `push` y `pull_request` hacia `main`, configurando Python 3.11, instalando dependencias y Chromium para Playwright, y ejecutando la suite E2E en modo headless.

---

## 🗂️ Estructura del Proyecto

```text
qa-automation-portfolio/
├── e2e-playwright/
│   ├── pages/
│   │   ├── login_page.py
│   │   ├── inventory_page.py
│   │   └── cart_checkout_page.py
│   ├── tests/
│   │   └── test_saucedemo.py
│   ├── conftest.py
│   └── requirements.txt
├── api-postman/
│   └── restful-booker.postman_collection.json
├── docs/
│   ├── test-cases.md
│   └── bug-report.md
├── .github/
│   └── workflows/
│       └── qa-ci.yml
├── .gitignore
└── README.md
```

---

## 🚀 Instalación y Ejecución Local

### Requisitos previos
- **Python 3.11+** instalado y disponible en el `PATH`.
- **Postman** (o **Newman** con Node.js) para ejecutar la colección de API.

### 1. Ejecutar las pruebas E2E con Playwright

```bash
# 1. Clonar el repositorio e ingresar al módulo E2E
git clone https://github.com/AbrahamSilverhand/qa-automation-portfolio.git
cd qa-automation-portfolio/e2e-playwright

# 2. Crear y activar entorno virtual
# En Linux / macOS:
python3 -m venv .venv
source .venv/bin/activate

# En Windows (PowerShell):
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 3. Instalar dependencias y el navegador Chromium
pip install -r requirements.txt
playwright install chromium

# 4. Ejecutar la suite completa en modo headless
pytest -v
```

> **Tip:** Si deseas visualizar la ejecución paso a paso en navegador visible, ejecuta:
> ```bash
> pytest -v --headed --slowmo 300
> ```

### 2. Ejecutar las pruebas de API (Postman / Newman)

**Opción A — Desde Postman Desktop:**
1. Abre Postman y selecciona **Import**.
2. Carga el archivo `api-postman/restful-booker.postman_collection.json`.
3. Haz clic en **Run collection** sobre *Restful-Booker API QA Suite* manteniendo el orden secuencial (1 a 5).

**Opción B — Desde terminal con Newman:**
```bash
npx newman run api-postman/restful-booker.postman_collection.json
```

---

## 📊 Resultados Esperados

Al ejecutar `pytest -v` dentro de `e2e-playwright/`, las 4 pruebas independientes deben completarse con estado **`4 passed`**:
- `test_successful_login_redirects_to_inventory` — `PASSED`
- `test_invalid_login_shows_error_message` — `PASSED`
- `test_add_and_remove_products_updates_cart_counter` — `PASSED`
- `test_complete_e2e_checkout_flow` — `PASSED`
