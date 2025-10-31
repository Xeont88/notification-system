from rest_framework import serializers
from .models import Notification, UserNotificationConfig


class NotificationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Notification
        fields = '__all__'
        read_only_fields = ('status', 'retry_count', 'created_at', 'sent_at')


class UserNotificationConfigSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserNotificationConfig
        fields = '__all__'
