import pytest


class TestAuthentication:
    """Test authentication endpoints"""

    def test_register_user_success(self, client, sample_user):
        """Test successful user registration"""
        response = client.post("/register", json=sample_user)
        assert response.status_code == 201
        data = response.json()
        assert data["name"] == sample_user["name"]
        assert data["email"] == sample_user["email"]
        assert "id" in data
        assert "created_at" in data

    def test_register_user_duplicate_email(self, client, sample_user):
        """Test registration with duplicate email"""
        # Register first user
        response = client.post("/register", json=sample_user)
        assert response.status_code == 201

        # Try to register with same email
        response = client.post("/register", json=sample_user)
        assert response.status_code == 400
        assert "Email already registered" in response.json()["detail"]

    def test_register_user_invalid_email(self, client):
        """Test registration with invalid email"""
        invalid_user = {
            "name": "Test",
            "email": "invalid-email",
            "password": "test123"
        }
        response = client.post("/register", json=invalid_user)
        assert response.status_code == 422

    def test_login_success(self, client, sample_user):
        """Test successful login"""
        # Register user first
        client.post("/register", json=sample_user)

        # Login
        login_data = {
            "email": sample_user["email"],
            "password": sample_user["password"]
        }
        response = client.post("/login", json=login_data)
        assert response.status_code == 200
        data = response.json()
        assert "access_token" in data
        assert data["token_type"] == "bearer"

    def test_login_invalid_email(self, client, sample_user):
        """Test login with non-existent email"""
        login_data = {
            "email": "nonexistent@example.com",
            "password": sample_user["password"]
        }
        response = client.post("/login", json=login_data)
        assert response.status_code == 401
        assert "Incorrect email or password" in response.json()["detail"]

    def test_login_invalid_password(self, client, sample_user):
        """Test login with wrong password"""
        # Register user first
        client.post("/register", json=sample_user)

        # Login with wrong password
        login_data = {
            "email": sample_user["email"],
            "password": "wrongpassword"
        }
        response = client.post("/login", json=login_data)
        assert response.status_code == 401
        assert "Incorrect email or password" in response.json()["detail"]

    def test_get_current_user(self, client, sample_user):
        """Test getting current user info"""
        # Register and login
        client.post("/register", json=sample_user)
        login_response = client.post("/login", json={
            "email": sample_user["email"],
            "password": sample_user["password"]
        })
        token = login_response.json()["access_token"]

        # Get current user
        response = client.get(
            "/me",
            headers={"Authorization": f"Bearer {token}"}
        )
        assert response.status_code == 200
        data = response.json()
        assert data["email"] == sample_user["email"]
        assert data["name"] == sample_user["name"]

    def test_get_current_user_no_token(self, client):
        """Test getting current user without token"""
        response = client.get("/me")
        assert response.status_code == 401

    def test_get_current_user_invalid_token(self, client):
        """Test getting current user with invalid token"""
        response = client.get(
            "/me",
            headers={"Authorization": "Bearer invalid_token"}
        )
        assert response.status_code == 401
