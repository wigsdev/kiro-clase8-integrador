"""Módulo de notificaciones — NotificationService."""

import uuid
from datetime import datetime, timezone

# Tipos de evento válidos
VALID_EVENT_TYPES = ["user_signup", "order_placed", "payment_received"]


class InvalidEventTypeError(Exception):
    """Se lanza cuando el tipo de evento no es soportado."""

    def __init__(self, event_type: str):
        self.event_type = event_type
        super().__init__(f"Tipo de evento no soportado: {event_type}")


class NotificationService:
    """Servicio de notificaciones con almacenamiento in-memory."""

    def __init__(self):
        self._notifications: list[dict] = []

    def send_notification(self, user_id: str, event_type: str, message: str) -> dict:
        """Registra una notificación con estado PENDING.

        Args:
            user_id: Identificador del usuario destinatario.
            event_type: Tipo de evento (debe ser válido).
            message: Contenido de la notificación.

        Returns:
            Diccionario con los datos de la notificación creada.

        Raises:
            ValueError: Si user_id o message son nulos/vacíos, o message > 500.
            InvalidEventTypeError: Si event_type no es válido.
        """
        if not user_id or not message:
            raise ValueError("user_id y message son requeridos")

        if len(message) > 500:
            raise ValueError("message excede 500 caracteres")

        if event_type not in VALID_EVENT_TYPES:
            raise InvalidEventTypeError(event_type)

        notification = {
            "id": str(uuid.uuid4()),
            "user_id": user_id,
            "event_type": event_type,
            "message": message,
            "status": "PENDING",
            "created_at": datetime.now(timezone.utc).isoformat(),
        }

        self._notifications.append(notification)
        return notification
