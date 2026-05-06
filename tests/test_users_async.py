import pytest
from httpx import AsyncClient, ASGITransport
from faker import Faker
from app.main import app, db

fake = Faker()

@pytest.fixture(autouse=True)
def clean_db():
    """Очищаем базу данных перед каждым тестом"""
    db.clear()

@pytest.mark.asyncio
async def test_create_user_async():
    """Асинхронный тест создания пользователя"""
    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://test"
    ) as client:
        user_data = {
            "username": fake.user_name(),
            "age": fake.random_int(min=19, max=100)
        }
        
        response = await client.post("/users", json=user_data)
        
        assert response.status_code == 201
        data = response.json()
        assert data["username"] == user_data["username"]
        assert data["age"] == user_data["age"]
        assert "id" in data

@pytest.mark.asyncio
async def test_get_existing_user_async():
    """Тест получения существующего пользователя"""
    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://test"
    ) as client:
        create_data = {
            "username": fake.user_name(),
            "age": fake.random_int(min=19, max=100)
        }
        create_response = await client.post("/users", json=create_data)
        user_id = create_response.json()["id"]
        
        get_response = await client.get(f"/users/{user_id}")
        assert get_response.status_code == 200
        assert get_response.json()["username"] == create_data["username"]

@pytest.mark.asyncio
async def test_get_nonexistent_user_async():
    """Тест получения несуществующего пользователя"""
    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://test"
    ) as client:
        response = await client.get("/users/99999")
        assert response.status_code == 404

@pytest.mark.asyncio
async def test_delete_user_async():
    """Тест удаления пользователя"""
    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://test"
    ) as client:
        create_data = {
            "username": fake.user_name(),
            "age": fake.random_int(min=19, max=100)
        }
        create_response = await client.post("/users", json=create_data)
        user_id = create_response.json()["id"]
        
        delete_response = await client.delete(f"/users/{user_id}")
        assert delete_response.status_code == 204
        
        get_response = await client.get(f"/users/{user_id}")
        assert get_response.status_code == 404

@pytest.mark.asyncio
async def test_double_delete_async():
    """Тест повторного удаления пользователя"""
    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://test"
    ) as client:
        create_data = {
            "username": fake.user_name(),
            "age": fake.random_int(min=19, max=100)
        }
        create_response = await client.post("/users", json=create_data)
        user_id = create_response.json()["id"]
        
        await client.delete(f"/users/{user_id}")
        
        second_delete = await client.delete(f"/users/{user_id}")
        assert second_delete.status_code == 404