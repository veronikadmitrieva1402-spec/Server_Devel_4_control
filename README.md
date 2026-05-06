# Контрольная работа №4

FastAPI приложение с миграциями, обработкой ошибок и тестированием.

## Установка и запуск

1. Клонируйте репозиторий
2. Создайте виртуальное окружение: `python -m venv venv`
3. Активируйте окружение: `source venv/bin/activate`
4. Установите зависимости: `pip install -r requirements.txt`
5. Примените миграции: `alembic upgrade head`
6. Запустите приложение: `uvicorn app.main:app --reload`

## Запуск тестов

```bash
pytest