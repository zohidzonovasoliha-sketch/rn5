import os
import time
from celery import Celery

# Читаем URL из переменных окружения (.env.docker), по умолчанию используем сервис redis
REDIS_URL = os.getenv("REDIS_URL", "redis://redis:6379/0")
BROKER_URL = os.getenv("CELERY_BROKER_URL", REDIS_URL)
BACKEND_URL = os.getenv("CELERY_RESULT_BACKEND", REDIS_URL)

celery_app = Celery(
    "tasks",
    broker=BROKER_URL,
    backend=BACKEND_URL
)

@celery_app.task(name="long_running_task")
def process_heavy_task(user_email: str):
    # Имитация долгого действия (отправка письма или генерация отчёта)
    time.sleep(10)
    return {"status": "completed", "message": f"Отчёт успешно отправлен на {user_email}"}
