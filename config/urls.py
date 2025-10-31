"""
URL configuration for notification_app project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.shortcuts import render
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from notification_app.views import NotificationViewSet, \
    UserNotificationConfigViewSet
from django.http import JsonResponse
# from django.views.decorators.csrf import csrf_exempt

router = DefaultRouter()
router.register(r'notifications', NotificationViewSet)
router.register(r'user-configs', UserNotificationConfigViewSet)


def home_view(request):
    return JsonResponse({
        'message'  : 'Notification System API',
        'endpoints': {
            'notifications': '/api/notifications/',
            'user_configs' : '/api/user-configs/',
            'admin'        : '/admin/'
        }
    })

# def home_view(request):
#     return render(request, 'home.html', {
#         'endpoints': {
#             'notifications': '/api/notifications/',
#             'user_configs': '/api/user-configs/',
#             'admin': '/admin/'
#         }
#     })

urlpatterns = [
    path('', home_view),  # Главная страница
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
]
