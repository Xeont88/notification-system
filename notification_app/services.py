import requests
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from django.conf import settings
from django.utils import timezone


class NotificationService:
    def __init__(self, user_config):
        self.config = user_config

    def send_email(self, notification):
        """Отправка email через SMTP"""
        try:
            if not self.config.is_email_enabled or not self.config.email:
                return False

            # Временная реализация для демонстрации логики
            if not hasattr(settings, 'EMAIL_HOST') or settings.DEBUG:
                print(f"DEBUG: Email sent to {self.config.email}")
                print(f"Title: {notification.title}")
                print(f"Message: {notification.message}")
                return True

            # Реальная отправка (раскомментировать когда нужно)
            # msg = MIMEMultipart()
            # msg['From'] = settings.EMAIL_HOST_USER
            # msg['To'] = self.config.email
            # msg['Subject'] = notification.title
            # msg.attach(MIMEText(notification.message, 'plain'))
            #
            # with smtplib.SMTP(settings.EMAIL_HOST,
            #                   settings.EMAIL_PORT) as server:
            #     if settings.EMAIL_USE_TLS:
            #         server.starttls()
            #     server.login(settings.EMAIL_HOST_USER,
            #                  settings.EMAIL_HOST_PASSWORD)
            #     server.send_message(msg)

            return True

        except Exception as e:
            print(f"Email error: {e}")
            return False

    def send_sms(self, notification):
        """Отправка SMS (эмуляция)"""
        try:
            if not self.config.is_sms_enabled or not self.config.phone:
                return False

            # Временная реализация для демонстрации логики
            print(f"DEBUG: SMS sent to {self.config.phone}")
            print(f"Message: {notification.message}")

            # Реальная отправка (раскомментировать когда нужно)
            # В реальном проекте здесь был бы код для SMS API
            # response = requests.post('SMS_API_URL', data={...})
            # return response.status_code == 200

            return True

        except Exception as e:
            print(f"SMS error: {e}")
            return False

    def send_telegram(self, notification):
        """Отправка в Telegram"""
        try:
            if not self.config.is_telegram_enabled or not self.config.telegram_chat_id:
                return False

            # Временная реализация для демонстрации логики
            print(f"DEBUG: Telegram message sent to chat {self.config.telegram_chat_id}")
            print(f"Title: {notification.title}")
            print(f"Message: {notification.message}")

            # Реальный код для Telegram (раскомментировать когда нужно)
            # if hasattr(settings, 'TELEGRAM_BOT_TOKEN'):
            #     response = requests.post(
            #         f"https://api.telegram.org/bot{settings.TELEGRAM_BOT_TOKEN}/sendMessage",
            #         json={
            #             'chat_id': self.config.telegram_chat_id,
            #             'text': f"*{notification.title}*\n\n{notification.message}",
            #             'parse_mode': 'Markdown'
            #         }
            #     )
            #     return response.status_code == 200

            return True

        except Exception as e:
            print(f"Telegram error: {e}")
            return False

    def send_notification(self, notification):
        """Основной метод отправки"""
        channels_order = []

        # Определяем порядок каналов
        if notification.preferred_channel == 'EMAIL':
            channels_order = ['EMAIL', 'SMS', 'TELEGRAM']
        elif notification.preferred_channel == 'SMS':
            channels_order = ['SMS', 'EMAIL', 'TELEGRAM']
        elif notification.preferred_channel == 'TELEGRAM':
            channels_order = ['TELEGRAM', 'EMAIL', 'SMS']

        # Пытаемся отправить по порядку
        for channel in channels_order:
            success = False

            if channel == 'EMAIL':
                success = self.send_email(notification)
            elif channel == 'SMS':
                success = self.send_sms(notification)
            elif channel == 'TELEGRAM':
                success = self.send_telegram(notification)

            if success:
                notification.status = 'SENT'
                notification.sent_at = timezone.now()
                notification.save()
                return {'success': True, 'channel': channel}

        # Если все каналы не сработали
        notification.status = 'FAILED'
        notification.retry_count += 1
        notification.save()
        return {'success': False, 'channel': None}
