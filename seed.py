from app.database import SessionLocal
from app.models import Product

db = SessionLocal()

# Добавляем поле description
product1 = Product(
    title="Ноутбук", 
    price=999.99, 
    count=10,
    description="Мощный ноутбук для работы и игр"
)
product2 = Product(
    title="Смартфон", 
    price=499.99, 
    count=25,
    description="Современный смартфон с отличной камерой"
)

db.add(product1)
db.add(product2)
db.commit()
db.close()

print("Данные успешно добавлены!")