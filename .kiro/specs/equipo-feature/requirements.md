# Requirements: Enviar Notificación

## US-1: Enviar notificación

### Requisitos funcionales (Sintaxis EARS)

**REQ-1.1 (Event-Driven)**
WHEN el sistema recibe un request POST /notifications con un payload JSON que contiene `user_id`, `event_type` y `message` válidos, THE SYSTEM SHALL registrar una notificación en la base de datos con estado "PENDING", asignar un UUID como identificador único, registrar un timestamp ISO 8601, y retornar HTTP 201 con el objeto de la notificación creada.

**REQ-1.2 (Unwanted Behavior)**
IF el campo `event_type` no pertenece a la lista de tipos válidos (`user_signup`, `order_placed`, `payment_received`) THEN THE SYSTEM SHALL responder con HTTP 400 y un cuerpo JSON `{"error": "Tipo de evento no soportado"}`.

**REQ-1.3 (Unwanted Behavior) [AMB → corregido: campos obligatorios]**
IF alguno de los campos obligatorios (`user_id`, `event_type`, `message`) está ausente, es nulo, o es un string vacío THEN THE SYSTEM SHALL responder con HTTP 400 y un cuerpo JSON `{"error": "Campos obligatorios faltantes: <lista de campos>"}`.

**REQ-1.4 (Unwanted Behavior) [GAP → cubierto: longitud máxima]**
IF el campo `message` excede 500 caracteres THEN THE SYSTEM SHALL responder con HTTP 400 y un cuerpo JSON `{"error": "El mensaje excede el límite de 500 caracteres"}`.

**REQ-1.5 (Unwanted Behavior) [GAP → cubierto: fallo de persistencia]**
IF la base de datos no está disponible o la operación de escritura falla THEN THE SYSTEM SHALL responder con HTTP 503 y un cuerpo JSON `{"error": "Servicio no disponible, intente más tarde"}`.

**REQ-1.6 (Behavioral) [GAP → cubierto: campos extra ignorados]**
WHEN el payload contiene campos adicionales no definidos en la especificación, THE SYSTEM SHALL ignorarlos y procesar únicamente `user_id`, `event_type` y `message`.

**REQ-1.7 (Behavioral) [GAP → cubierto: duplicados]**
WHEN se recibe una notificación con los mismos `user_id`, `event_type` y `message` que una existente, THE SYSTEM SHALL crear un nuevo registro independiente (se permiten duplicados, cada notificación es un evento distinto).

### Tipos de evento válidos

| Tipo              | Descripción                     |
|-------------------|---------------------------------|
| `user_signup`     | Registro de nuevo usuario       |
| `order_placed`    | Orden creada                    |
| `payment_received`| Pago recibido                   |

### Modelo de respuesta exitosa (201)

```json
{
  "id": "uuid-v4",
  "user_id": "string",
  "event_type": "string",
  "message": "string",
  "status": "PENDING",
  "created_at": "ISO-8601"
}
```

### Modelo de respuesta de error (400 / 503)

```json
{
  "error": "string con descripción del error"
}
```

### Criterios de aceptación

- [ ] Al recibir un evento válido, se crea un registro de notificación con estado "PENDING" y un UUID único.
- [ ] La respuesta exitosa retorna HTTP 201 con el objeto completo de la notificación.
- [ ] Al recibir un `event_type` no soportado, se retorna HTTP 400 con `{"error": "Tipo de evento no soportado"}`.
- [ ] Al recibir campos obligatorios vacíos o ausentes, se retorna HTTP 400 indicando cuáles faltan.
- [ ] Al recibir un `message` de más de 500 caracteres, se retorna HTTP 400 con error descriptivo.
- [ ] Si la persistencia falla, se retorna HTTP 503.
- [ ] Campos extra en el payload se ignoran sin error.
- [ ] Dos requests idénticos generan dos registros independientes.

### Preguntas abiertas

1. **¿Se requiere autenticación/autorización?** — No se define quién puede invocar el endpoint. Si se necesita, agregar REQ sobre token/API key.
2. **¿Validar existencia de `user_id`?** — Actualmente se acepta cualquier string no vacío. ¿Se debe verificar contra un servicio de usuarios?
3. **¿Rate limiting?** — No se define protección contra abuso. ¿Se necesita un límite de requests por usuario/IP?
4. **¿Transiciones de estado?** — Solo se define "PENDING". ¿Hay flujo posterior (PENDING → SENT → FAILED)? ¿Lo cubre otra US?
