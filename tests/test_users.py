from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_create_user():
    """Тест создания пользователя"""
    response = client.post(
        "/users",
        json={"username": "testuser", "age": 25}
    )
    assert response.status_code == 201
    data = response.json()
    assert data["username"] == "testuser"
    assert data["age"] == 25
    assert "id" in data

def test_get_existing_user():
    """Тест получения существующего пользователя"""
    create_response = client.post(
        "/users",
        json={"username": "getuser", "age": 30}
    )
    user_id = create_response.json()["id"]
    
    get_response = client.get(f"/users/{user_id}")
    assert get_response.status_code == 200
    assert get_response.json()["username"] == "getuser"

def test_get_nonexistent_user():
    """Тест получения несуществующего пользователя"""
    response = client.get("/users/9999")
    assert response.status_code == 404

def test_delete_user():
    """Тест удаления пользователя"""
    create_response = client.post(
        "/users",
        json={"username": "deleteuser", "age": 35}
    )
    user_id = create_response.json()["id"]
    
    delete_response = client.delete(f"/users/{user_id}")
    assert delete_response.status_code == 204
    
    get_response = client.get(f"/users/{user_id}")
    assert get_response.status_code == 404