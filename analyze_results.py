import os
import django

# Настройка Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.db.models import Count, Q
from notification_app.models import Notification


def analyze_notifications(last_n: int):
    """Анализирует результаты отправки уведомлений"""

    total = Notification.objects.count()
    sent = Notification.objects.filter(status='SENT').count()
    failed = Notification.objects.filter(status='FAILED').count()
    pending = Notification.objects.filter(status='PENDING').count()

    print("СТАТИСТИКА УВЕДОМЛЕНИЙ:")
    print(f"Всего уведомлений: {total}")
    if total > 0:
        print(f"Успешно отправлено: {sent} ({sent / total * 100:.1f}%)")
        print(f"Не удалось отправить: {failed} ({failed / total * 100:.1f}%)")
        print(f"В ожидании: {pending} ({pending / total * 100:.1f}%)")
    else:
        print("Нет данных для анализа")

    # Статистика по каналам
    channel_stats = Notification.objects.values('preferred_channel').annotate(
            total=Count('id'),
            sent=Count('id', filter=Q(status='SENT')),
            failed=Count('id', filter=Q(status='FAILED'))
    )

    print("\nСТАТИСТИКА ПО КАНАЛАМ:")
    for stat in channel_stats:
        if stat['total'] > 0:
            success_rate = stat['sent'] / stat['total'] * 100
            print(f"{stat['preferred_channel']}: {stat['total']} total, {stat['sent']} sent ({success_rate:.1f}%)")
        else:
            print(f"{stat['preferred_channel']}: 0 total")


    recent = Notification.objects.select_related('user').order_by(
            '-created_at')[:last_n]
    for n in recent:
        print(f"User {n.user.username}: {n.title} -> {n.status}")


if __name__ == "__main__":
    last_x_notifications = 100
    analyze_notifications(last_x_notifications)
