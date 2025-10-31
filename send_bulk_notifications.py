import os
import django
import random
import requests
import time
from concurrent.futures import ThreadPoolExecutor

# Настройка Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.contrib.auth.models import User


def send_notification_to_user(user_id):
    """Отправляет уведомление одному пользователю"""
    channels = ['EMAIL', 'SMS', 'TELEGRAM']

    notification_data = {
        "user"             : user_id,
        "title"            : f"Тестовое уведомление для пользователя {user_id}",
        "message"          : "Это автоматически сгенерированное тестовое уведомление для проверки системы.",
        "preferred_channel": random.choice(channels)
    }

    try:
        response = requests.post(
                "http://127.0.0.1:8000/api/notifications/",
                json=notification_data,
                timeout=10
        )

        if response.status_code == 201:
            return f"User {user_id}: Успешно отправлено через {notification_data['preferred_channel']}"
        else:
            return f"User {user_id}: Ошибка {response.status_code} - {response.text}"

    except Exception as e:
        return f"User {user_id}: Исключение - {str(e)}"


def send_bulk_notifications(user_count=100, max_workers=5):
    """Отправляет уведомления множеству пользователей"""
    # Получаем ID всех пользователей (кроме суперпользователей)
    user_ids = User.objects.filter(is_superuser=False).values_list('id',
                                                                   flat=True)

    if user_count > len(user_ids):
        user_count = len(user_ids)
        print(f"Доступно только {user_count} пользователей")

    # Выбираем случайных пользователей
    selected_users = random.sample(list(user_ids), user_count)

    print(f"Начинаем отправку {user_count} уведомлений...")
    start_time = time.time()

    # Используем многопоточность для ускорения
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        results = list(executor.map(send_notification_to_user, selected_users))

    end_time = time.time()

    # Выводим результаты
    success_count = sum(1 for r in results if 'Успешно' in r)
    failure_count = sum(1 for r in results if 'Ошибка' in r)

    print("\nПримеры результатов:")
    for result in results[:10]:
        print(f" {result}")

    print("\n" + "=" * 50)
    print("РЕЗУЛЬТАТЫ МАССОВОЙ ОТПРАВКИ:")
    print(f"Всего отправок: {len(results)}")
    print(f"Успешных: {success_count}")
    print(f"Неудачных: {failure_count}")
    print(f"Время выполнения: {end_time - start_time:.2f} секунд")
    print(f"Скорость: {len(results) / (end_time - start_time):.2f} уведомлений/секунду")


if __name__ == "__main__":
    send_bulk_notifications(user_count=100, max_workers=10)
