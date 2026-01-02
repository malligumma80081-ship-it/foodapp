def test_signup(client):
    response = client.post(
        "/api/auth/signup",
        json={
            "username": "testuser",
            "email": "test@example.com",
            "password": "testpassword",
            "full_name": "Test User",
            "role": "customer"
        },
    )
    assert response.status_code == 200
    data = response.json()
    assert data["username"] == "testuser"
    assert "id" in data

def test_login(client):
    # First signup
    client.post(
        "/api/auth/signup",
        json={
            "username": "loginuser",
            "email": "login@example.com",
            "password": "loginpassword",
            "role": "customer"
        },
    )
    
    # Then login
    response = client.post(
        "/api/auth/login",
        data={"username": "loginuser", "password": "loginpassword"},
    )
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"
