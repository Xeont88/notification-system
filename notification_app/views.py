from rest_framework import viewsets, status
from rest_framework.response import Response
from .models import Notification, UserNotificationConfig
from .serializers import NotificationSerializer, \
    UserNotificationConfigSerializer
from .services import NotificationService


class NotificationViewSet(viewsets.ModelViewSet):
    queryset = Notification.objects.all()
    serializer_class = NotificationSerializer

    def create(self, request):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            notification = serializer.save()

            # Получаем конфиг пользователя
            try:
                user_config = UserNotificationConfig.objects.get(
                        user=notification.user)
            except UserNotificationConfig.DoesNotExist:
                return Response(
                        {'error': 'User notification config not found'},
                        status=status.HTTP_400_BAD_REQUEST
                )

            # Отправляем уведомление
            service = NotificationService(user_config)
            result = service.send_notification(notification)

            if result['success']:
                return Response(serializer.data, status=status.HTTP_201_CREATED)
            else:
                return Response(
                        {'error': 'All notification channels failed'},
                        status=status.HTTP_500_INTERNAL_SERVER_ERROR
                )

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class UserNotificationConfigViewSet(viewsets.ModelViewSet):
    queryset = UserNotificationConfig.objects.all()
    serializer_class = UserNotificationConfigSerializer
