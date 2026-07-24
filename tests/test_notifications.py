"""Tests unitarios para NotificationService."""

import uuid

import pytest

from src.notifications import (
    InvalidEventTypeError,
    NotificationService,
)


@pytest.fixture
def service():
    """Instancia limpia de NotificationService para cada test."""
    return NotificationService()


class TestSendNotification:
    """Tests para send_notification."""

    def test_evento_valido_retorna_status_pending(self, service):
        """Enviar notificación con evento válido retorna dict con status PENDING."""
        result = service.send_notification(
            user_id="user-123",
            event_type="user_signup",
            message="Bienvenido al sistema",
        )

        assert isinstance(result, dict)
        assert result["status"] == "PENDING"

    def test_evento_valido_genera_uuid(self, service):
        """Enviar notificación con evento válido genera un id UUID válido."""
        result = service.send_notification(
            user_id="user-123",
            event_type="order_placed",
            message="Tu orden fue creada",
        )

        # Verificar que el id es un UUID v4 válido
        parsed = uuid.UUID(result["id"], version=4)
        assert str(parsed) == result["id"]

    def test_evento_invalido_lanza_error(self, service):
        """Enviar notificación con evento inválido lanza InvalidEventTypeError."""
        with pytest.raises(InvalidEventTypeError) as exc_info:
            service.send_notification(
                user_id="user-123",
                event_type="evento_inexistente",
                message="Este evento no existe",
            )

        assert "evento_inexistente" in str(exc_info.value)

    def test_notificacion_se_almacena_en_bd_interna(self, service):
        """La notificación se almacena en la base de datos interna del servicio."""
        service.send_notification(
            user_id="user-456",
            event_type="payment_received",
            message="Pago recibido correctamente",
        )

        assert len(service._notifications) == 1
        assert service._notifications[0]["user_id"] == "user-456"
        assert service._notifications[0]["event_type"] == "payment_received"

    @pytest.mark.parametrize(
        "user_id,message",
        [
            ("", "Un mensaje válido"),
            (None, "Un mensaje válido"),
            ("user-123", ""),
            ("user-123", None),
            ("", ""),
            (None, None),
        ],
    )
    def test_campos_obligatorios_vacios_lanza_valueerror(
        self, service, user_id, message
    ):
        """REQ-1.3: user_id y message vacíos o nulos lanzan ValueError."""
        with pytest.raises(ValueError, match="user_id y message son requeridos"):
            service.send_notification(
                user_id=user_id,
                event_type="user_signup",
                message=message,
            )

    def test_message_excede_500_caracteres_lanza_valueerror(self, service):
        """REQ-1.4: message > 500 caracteres lanza ValueError."""
        mensaje_largo = "x" * 501
        with pytest.raises(ValueError, match="message excede 500 caracteres"):
            service.send_notification(
                user_id="user-123",
                event_type="user_signup",
                message=mensaje_largo,
            )
