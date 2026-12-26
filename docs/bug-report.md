# Reporte de Defectos (Bug Reports)

Este documento presenta ejemplos reales y estructurados de reportes de bugs bajo estándares profesionales de QA, priorizando reproducibilidad, impacto en negocio y diagnóstico técnico.

---

## BUG-001: El campo "Last Name" sobrescribe el valor de "First Name" y bloquea el checkout con `problem_user`

- **ID:** `BUG-001`
- **Título:** El formulario de Checkout Step One impide ingresar el apellido y sobrescribe el nombre al autenticarse con `problem_user`
- **Entorno:**
  - **Aplicación:** SauceDemo (`https://www.saucedemo.com/checkout-step-one.html`)
  - **Navegador:** Chromium 133 / Playwright 1.50.0
  - **Sistema Operativo:** Windows 11 Pro (x64)
  - **Usuario de prueba:** `problem_user`
- **Severidad:** Crítica (Bloqueante del flujo de compra)
- **Prioridad:** Alta (P1)

### Pasos para reproducir
1. Navegar a `https://www.saucedemo.com/`.
2. Iniciar sesión con usuario `problem_user` y contraseña `secret_sauce`.
3. Agregar el producto *Sauce Labs Backpack* al carrito desde `/inventory.html`.
4. Hacer clic en el ícono del carrito y luego en el botón **Checkout**.
5. En `/checkout-step-one.html`, escribir `Laura` en el campo **First Name**.
6. Intentar escribir `Mendez` en el campo **Last Name**.
7. Completar el campo **Zip/Postal Code** con `28001` y hacer clic en **Continue**.

### Resultado Actual
Al escribir en el input **Last Name**, el valor ingresado sobrescribe el contenido del campo **First Name**, dejando **Last Name** completamente vacío. Al presionar **Continue**, el formulario rechaza el envío mostrando el error: `Error: Last Name is required`, impidiendo avanzar al resumen de compra.

### Resultado Esperado
Cada campo de texto del formulario debe mantener su estado independiente (`First Name = "Laura"`, `Last Name = "Mendez"`, `Postal Code = "28001"`) y permitir avanzar correctamente hacia `/checkout-step-two.html`.

### Notas Técnicas
- Al inspeccionar los manejadores de eventos en el componente React de `CheckoutInfo`, el evento `onChange` del input `[data-test="lastName"]` actualiza el mismo estado que `[data-test="firstName"]` cuando el usuario tiene el perfil defectuoso `problem_user`.
- No se observan errores 4xx/5xx en la pestaña Network; el defecto es 100% de lógica de estado en el cliente (frontend).
- Impacto de negocio: Conversión del checkout caída al 0% para cuentas afectadas.

---

## BUG-002: El endpoint `POST /booking` acepta fechas de `checkout` anteriores a `checkin` sin validación de dominio

- **ID:** `BUG-002`
- **Título:** La API de Restful-Booker permite crear reservas con rango de fechas invertido (`checkout` menor que `checkin`)
- **Entorno:**
  - **Servicio:** Restful-Booker API (`https://restful-booker.herokuapp.com/booking`)
  - **Herramienta:** Postman v11 / Newman
  - **Método y Endpoint:** `POST /booking`
  - **Headers:** `Content-Type: application/json`, `Accept: application/json`
- **Severidad:** Media (Integridad de datos)
- **Prioridad:** Media (P2)

### Pasos para reproducir
1. Abrir Postman y configurar una petición `POST` hacia `https://restful-booker.herokuapp.com/booking`.
2. Establecer los headers `Content-Type: application/json` y `Accept: application/json`.
3. Enviar el siguiente payload con fecha de salida anterior a la fecha de entrada:
   ```json
   {
     "firstname": "Carlos",
     "lastname": "Vega",
     "totalprice": 180,
     "depositpaid": true,
     "bookingdates": {
       "checkin": "2025-08-20",
       "checkout": "2025-08-10"
     },
     "additionalneeds": "None"
   }
   ```
4. Inspeccionar el código HTTP y el cuerpo de la respuesta.

### Resultado Actual
El servidor responde con `200 OK`, persiste la reserva y devuelve un `bookingid` válido almacenando `checkin: "2025-08-20"` y `checkout: "2025-08-10"`.

### Resultado Esperado
La API debe validar las reglas de negocio sobre fechas y rechazar la solicitud con código `400 Bad Request` (o `422 Unprocessable Entity`), devolviendo un mensaje estructurado indicando que la fecha de `checkout` debe ser posterior a la fecha de `checkin`.

### Notas Técnicas
- El esquema de entrada en el backend no aplica validación temporal cruzada entre `bookingdates.checkin` y `bookingdates.checkout` (ni valida fechas malformadas en formato ISO-8601).
- Riesgo asociado: Generación de registros corruptos en facturación, cálculo negativo de noches reservadas e inconsistencias en integraciones de disponibilidad hotelera.
- Recomendación: Incorporar validación de contrato (por ejemplo, con Joi, Zod o Pydantic en la capa DTO) antes de persistir el registro y cubrir el escenario negativo en la suite de pruebas de API.
