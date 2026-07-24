# Tasks: Enviar Notificación

## Task 1: Crear `requirements.txt` con dependencias del proyecto

- [ ] Crear archivo `requirements.txt` en la raíz del proyecto.
- [ ] Incluir `pytest` para testing.
- [ ] Incluir `flask` para la capa HTTP.

## Task 2: Implementar la lógica en `src/notifications.py`

- [ ] Crear el archivo `src/notifications.py`.
- [ ] Definir la excepción `InvalidEventTypeError`.
- [ ] Definir la lista de tipos de evento válidos: `user_signup`, `order_placed`, `payment_received`.
- [ ] Implementar la clase `NotificationService` con almacenamiento in-memory.
- [ ] Implementar el método `send_notification(user_id, event_type, message)`:
  - Validar `event_type` contra tipos válidos; lanzar `InvalidEventTypeError` si no es válido.
  - Crear registro con `id` (UUID), `user_id`, `event_type`, `message`, `status="PENDING"`, `created_at`.
  - Almacenar el registro y retornarlo como diccionario.

## Task 3: Crear tests unitarios en `tests/test_notifications.py`

- [ ] Crear el archivo `tests/test_notifications.py`.
- [ ] Test: enviar notificación con evento válido retorna dict con status "PENDING".
- [ ] Test: enviar notificación con evento válido genera un `id` UUID válido.
- [ ] Test: enviar notificación con evento inválido lanza `InvalidEventTypeError`.
- [ ] Test: verificar que la notificación se almacena en la base de datos interna del servicio.
