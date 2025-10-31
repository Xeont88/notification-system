import os
import django
import random
from faker import Faker

# Настройка Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.contrib.auth.models import User
from notification_app.models import UserNotificationConfig


def generate_test_users(count=100):
    fake = Faker('ru_RU')
    users_created = 0

    for i in range(count):
        try:
            # Создаем пользователя
            username = f"test_user_{i + 1}"
            email = fake.email()

            user = User.objects.create_user(
                    username=username,
                    email=email,
                    password='testpass123'
            )

            # Создаем конфиг уведомлений
            UserNotificationConfig.objects.create(
                    user=user,
                    email=email,
                    phone=fake.phone_number()[:15],
                    telegram_chat_id=str(random.randint(1000000, 9999999)),
                    is_email_enabled=random.choice([True, False]),
                    is_sms_enabled=random.choice([True, False]),
                    is_telegram_enabled=random.choice([True, False])
            )

            users_created += 1
            print(f"Создан пользователь {username}")

        except Exception as e:
            print(f"Ошибка при создании пользователя {i + 1}: {e}")

    return users_created


if __name__ == "__main__":
    count = 100
    created = generate_test_users(count)
    print(f"\nУспешно создано {created} пользователей из {count} запланированных")
