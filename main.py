from fastapi import FastAPI
from celery.result import AsyncResult
from celery_worker import celery_app, process_heavy_task
from strawberry.fastapi import GraphQLRouter
from graphql_schema import schema

app = FastAPI()

# 1. Эндпоинт, запускающий фоновую задачу
@app.post("/send-report/")
def trigger_report(email: str):
    # Вызов задачи через .delay(), которая не блокирует основной поток
    task = process_heavy_task.delay(email)
    return {
        "message": "Задача принята в обработку",
        "task_id": task.id
    }

graphql_app = GraphQLRouter(schema) #GraphQL-роутер
app.include_router(graphql_app, prefix="/graphql")

# 2. Эндпоинт для проверки статуса задачи по её ID
@app.get("/tasks/{task_id}")
def get_task_status(task_id: str):
    task_result = AsyncResult(task_id, app=celery_app)
    
    response = {
        "task_id": task_id,
        "status": task_result.status,  # PENDING, STARTED, SUCCESS или FAILURE
        "result": None
    }
    
    # Если задача завершилась успешно, возвращаем результат
    if task_result.ready():
        response["result"] = task_result.result
        
    return response
