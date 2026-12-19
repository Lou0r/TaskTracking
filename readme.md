
# TaskTracker

TaskTracker — веб-приложение для управления задачами, разработанное с использованием Python и Django.

Проект позволяет пользователям создавать задания, управлять их выполнением, оставлять комментарии и отслеживать сроки.

## Основные возможности

- Регистрация и авторизация пользователей.
- Создание, просмотр, редактирование и удаление заданий.
- Персональные списки заданий для каждого пользователя.
- Статусы заданий:
  - Новое
  - В процессе
  - На проверке
  - Завершено
- Приоритеты:
  - Низкий
  - Средний
  - Высокий
  - Критический
- Установка срока выполнения.
- Комментарии к заданиям.
- Фильтрация по статусу, приоритету и сроку выполнения.
- Разграничение прав доступа.
- Административная панель Django.

## Используемые технологии

- Python
- Django
- SQLite
- HTML5
- CSS3
- Bootstrap 5
- JavaScript
- Git и GitHub

## Структура проекта

```text
TaskTracking/
├── accounts/
├── tasks/
├── config/
├── templates/
├── static/
├── manage.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Установка и запуск

### 1. Клонирование репозитория

```bash
git clone https://github.com/Lou0r/TaskTracking.git
cd TaskTracking
```

### 2. Создание виртуального окружения

```bash
python -m venv .venv
```

### 3. Активация виртуального окружения

Windows PowerShell:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate.ps1
```

### 4. Установка зависимостей

```bash
pip install -r requirements.txt
```

### 5. Применение миграций

```bash
python manage.py migrate
```

### 6. Создание администратора

```bash
python manage.py createsuperuser
```

### 7. Запуск сервера

```bash
python manage.py runserver
```

После запуска приложение будет доступно по адресу:

http://127.0.0.1:8000/

Административная панель:

http://127.0.0.1:8000/admin/

## Автор

Lou0r

<img width="1896" height="934" alt="image" src="https://github.com/user-attachments/assets/a709f0c9-3692-468b-a7cf-84d1f540ceeb" />

<img width="1896" height="931" alt="image" src="https://github.com/user-attachments/assets/ea02590d-b97e-4aef-ad3a-544f43a643b6" />

<img width="1899" height="937" alt="image" src="https://github.com/user-attachments/assets/31311e50-34be-4e43-8512-9a484b54f3e2" />




