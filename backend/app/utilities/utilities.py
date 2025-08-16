import logging
import os
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from smtplib import SMTPException

from dotenv import load_dotenv

load_dotenv()

# Configurar logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def sendEmail(html, subject, to):
    """
    Envía un correo electrónico en formato HTML

    Args:
        html (str): Contenido HTML del correo
        subject (str): Asunto del correo
        to (str): Dirección de correo del destinatario

    Returns:
        bool: True si se envió correctamente, False en caso contrario
    """
    # Validar parámetros
    if not all([html, subject, to]):
        logger.error("Faltan parámetros requeridos para enviar el correo")
        return False

    # Validar variables de entorno
    smtp_user = os.getenv("SMTP_USER")
    smtp_password = os.getenv("SMTP_PASSWORD")
    smtp_server = os.getenv("SMTP_SERVER")
    smtp_port = os.getenv("SMTP_PORT")

    if not all([smtp_user, smtp_password, smtp_server, smtp_port]):
        logger.error("Faltan variables de entorno SMTP")
        return False

    # Crear mensaje
    msg = MIMEMultipart("alternative")
    msg["Subject"] = subject
    msg["From"] = smtp_user
    msg["To"] = to

    # Adjuntar contenido HTML
    msg.attach(MIMEText(html, "html"))

    server = None
    try:
        # Conectar al servidor SMTP
        logger.info(f"Conectando al servidor SMTP: {smtp_server}:{smtp_port}")
        server = smtplib.SMTP(smtp_server, int(smtp_port))

        # Habilitar TLS si está disponible
        if server.has_extn("STARTTLS"):
            server.starttls()
            logger.info("TLS habilitado")

        # Autenticarse
        server.login(smtp_user, smtp_password)
        logger.info("Autenticación exitosa")

        # Enviar mensaje (CORRECCIÓN: usar msg directamente)
        server.send_message(msg)
        logger.info(f"Correo enviado exitosamente a {to}")

        return True

    except SMTPException as e:
        logger.error(f"Error SMTP: {str(e)}")
        return False
    except Exception as e:
        logger.error(f"Error inesperado: {str(e)}")
        return False
    finally:
        # Asegurar que la conexión se cierre
        if server:
            try:
                server.quit()
                logger.info("Conexión SMTP cerrada")
            except Exception:
                pass  # Ignorar errores al cerrar
