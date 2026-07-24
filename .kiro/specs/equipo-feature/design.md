# Design: Enviar Notificación

## Módulo

`src/notifications.py`

## Clase principal

### `NotificationService`

Servicio encargado de gestionar el envío y registro de notificaciones.

## Modelo de datos

```python
Notification = {
    "id": str,           # Identificador único (UUID)
    "user_id": str,      # ID del usuario destinatario
    "event_type": str,   # Tipo de evento (debe ser válido)
    "message": str,      # Contenido de la notificación
    "status": str,       # Estado: "PENDING", "SENT", "FAILED"
    "created_at": str    # Timestamp ISO 8601
}
```

## Tipos de evento válidos

- `user_signup`
- `order_placed`
- `payment_received`

## Método principal

### `send_notification(user_id: str, event_type: str, message: str) -> dict`

**Responsabilidad:** Validar los datos de entrada, registrar la notificación en la base de datos con estado "PENDING" y retornar el registro creado.

**Flujo:**

1. Validar que `event_type` pertenece a los tipos soportados.
   - Si no es válido, lanzar `InvalidEventTypeError` con mensaje "Tipo de evento no soportado".
2. Crear el registro de notificación con estado "PENDING".
3. Almacenar en la base de datos (in-memory list para simplicidad).
4. Retornar el diccionario de la notificación creada.

## Manejo de errores

| Error                   | Código HTTP | Mensaje                       |
|-------------------------|-------------|-------------------------------|
| `InvalidEventTypeError` | 400         | Tipo de evento no soportado   |

## Dependencias

- `uuid` (stdlib) para generación de IDs.
- `datetime` (stdlib) para timestamps.
- Flask para la capa HTTP (especificada en `requirements.txt`).
