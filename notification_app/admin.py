from django.contrib import admin
from .models import Notification, UserNotificationConfig


@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'title', 'status', 'preferred_channel',
                    'created_at']
    list_filter = ['status', 'preferred_channel']


@admin.register(UserNotificationConfig)
class UserNotificationConfigAdmin(admin.ModelAdmin):
    list_display = ['user', 'email', 'phone', 'is_email_enabled',
                    'is_sms_enabled', 'is_telegram_enabled']
