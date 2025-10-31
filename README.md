# Notification System

Django-based notification system with multiple delivery channels and fallback mechanism.

## Features

- Multiple delivery channels: Email, SMS, Telegram
- Automatic fallback to alternative channels
- REST API for notification management
- Bulk notification testing
- Admin interface for data management

## Tech Stack

- Django 5.2.7
- djangorestframework 3.16.1
- requests 2.32.5
- python-dotenv 1.2.1
- Faker	37.12.0

## Installation

Clone the repository:
```bash
git clone <repository-url>
cd notification-system
```
Create virtual environment and activate it:
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
```
Install dependencies:
```bash
pip install -r requirements.txt
```
Set up environment variables:
```bash
cp .env.example .env
# Edit .env with your settings
```
Run migrations:
```bash
python manage.py migrate
```
Create superuser:
```bash
python manage.py createsuperuser
```
Start development server:
```bash
python manage.py runserver
```

## API Documentation
Endpoints
- GET/POST /api/notifications/ - List and create notifications
- GET/PUT /api/user-configs/ - User notification settings

## Create Notification Example
```bash
curl -X POST http://127.0.0.1:8000/api/notifications/ \
  -H "Content-Type: application/json" \
  -d '{
    "user": 1,
    "title": "Test Notification",
    "message": "This is a test message",
    "preferred_channel": "EMAIL"
  }'
```

## Testing
```bash
### Generate test users
python generate_test_data.py

### Send test notifications
python send_bulk_notifications.py

### Analyze results
python analyze_results.py
```

## Project Structure
```Text
notification-system/
├── config/                 # Django settings
├── notifications/          # Main app
│   ├── models.py          # Data models
│   ├── views.py           # API views
│   ├── services.py        # Business logic
│   └── urls.py            # App URLs
├── generate_test_data.py   # Test data generator
├── requirements.txt        # Dependencies
└── manage.py              # Django management
```

## License
MIT
