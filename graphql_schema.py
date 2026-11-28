import strawberry
from typing import List

# Описание типа сущности для GraphQL
@strawberry.type
class ItemType:
    id: int
    title: str
    description: str
    price: float

# Имитация базы данных
fake_items_db = [
    ItemType(id=1, title="Ноутбук", description="Игровой ноутбук 16 ГБ ОЗУ", price=1200.0),
    ItemType(id=2, title="Мышь", description="Беспроводная оптическая мышь", price=25.5),
]

# Описание запросов (Query)
@strawberry.type
class Query:
    @strawberry.field
    def items(self) -> List[ItemType]:
        return fake_items_db

schema = strawberry.Schema(query=Query)
