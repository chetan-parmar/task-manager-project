import pytest


class TestTasks:
    """Test task management endpoints"""

    @pytest.fixture
    def auth_headers(self, client, sample_user):
        """Get authentication headers for requests"""
        # Register user
        client.post("/register", json=sample_user)
        # Login
        login_response = client.post("/login", json={
            "email": sample_user["email"],
            "password": sample_user["password"]
        })
        token = login_response.json()["access_token"]
        return {"Authorization": f"Bearer {token}"}

    def test_create_task_success(self, client, auth_headers, sample_task):
        """Test successful task creation"""
        response = client.post("/tasks", json=sample_task, headers=auth_headers)
        assert response.status_code == 201
        data = response.json()
        assert data["title"] == sample_task["title"]
        assert data["description"] == sample_task["description"]
        assert data["status"] == sample_task["status"]
        assert "id" in data
        assert "created_at" in data
        assert "owner_id" in data

    def test_create_task_unauthorized(self, client, sample_task):
        """Test creating task without authentication"""
        response = client.post("/tasks", json=sample_task)
        assert response.status_code == 401

    def test_get_tasks_empty(self, client, auth_headers):
        """Test getting tasks when none exist"""
        response = client.get("/tasks", headers=auth_headers)
        assert response.status_code == 200
        assert response.json() == []

    def test_get_tasks_with_data(self, client, auth_headers, sample_task):
        """Test getting tasks when tasks exist"""
        # Create a task
        client.post("/tasks", json=sample_task, headers=auth_headers)

        # Get tasks
        response = client.get("/tasks", headers=auth_headers)
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 1
        assert data[0]["title"] == sample_task["title"]

    def test_get_task_by_id_success(self, client, auth_headers, sample_task):
        """Test getting a specific task by ID"""
        # Create a task
        create_response = client.post("/tasks", json=sample_task, headers=auth_headers)
        task_id = create_response.json()["id"]

        # Get the task
        response = client.get(f"/tasks/{task_id}", headers=auth_headers)
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == task_id
        assert data["title"] == sample_task["title"]

    def test_get_task_by_id_not_found(self, client, auth_headers):
        """Test getting a non-existent task"""
        response = client.get("/tasks/999", headers=auth_headers)
        assert response.status_code == 404
        assert "Task not found" in response.json()["detail"]

    def test_update_task_success(self, client, auth_headers, sample_task):
        """Test successful task update"""
        # Create a task
        create_response = client.post("/tasks", json=sample_task, headers=auth_headers)
        task_id = create_response.json()["id"]

        # Update the task
        update_data = {
            "title": "Updated Task Title",
            "status": "Completed"
        }
        response = client.put(f"/tasks/{task_id}", json=update_data, headers=auth_headers)
        assert response.status_code == 200
        data = response.json()
        assert data["title"] == "Updated Task Title"
        assert data["status"] == "Completed"
        # Description should remain unchanged
        assert data["description"] == sample_task["description"]

    def test_update_task_not_found(self, client, auth_headers):
        """Test updating a non-existent task"""
        update_data = {"title": "Updated"}
        response = client.put("/tasks/999", json=update_data, headers=auth_headers)
        assert response.status_code == 404
        assert "Task not found" in response.json()["detail"]

    def test_delete_task_success(self, client, auth_headers, sample_task):
        """Test successful task deletion"""
        # Create a task
        create_response = client.post("/tasks", json=sample_task, headers=auth_headers)
        task_id = create_response.json()["id"]

        # Delete the task
        response = client.delete(f"/tasks/{task_id}", headers=auth_headers)
        assert response.status_code == 204

        # Verify task is deleted
        get_response = client.get(f"/tasks/{task_id}", headers=auth_headers)
        assert get_response.status_code == 404

    def test_delete_task_not_found(self, client, auth_headers):
        """Test deleting a non-existent task"""
        response = client.delete("/tasks/999", headers=auth_headers)
        assert response.status_code == 404
        assert "Task not found" in response.json()["detail"]

    def test_task_isolation_between_users(self, client, sample_user, sample_task):
        """Test that users can only see their own tasks"""
        # Register first user and create task
        user1 = sample_user
        client.post("/register", json=user1)
        login1 = client.post("/login", json={
            "email": user1["email"],
            "password": user1["password"]
        })
        token1 = login1.json()["access_token"]
        headers1 = {"Authorization": f"Bearer {token1}"}

        # Create task as user 1
        task_response = client.post("/tasks", json=sample_task, headers=headers1)
        task_id = task_response.json()["id"]

        # Register second user
        user2 = {
            "name": "User Two",
            "email": "user2@example.com",
            "password": "password123"
        }
        client.post("/register", json=user2)
        login2 = client.post("/login", json={
            "email": user2["email"],
            "password": user2["password"]
        })
        token2 = login2.json()["access_token"]
        headers2 = {"Authorization": f"Bearer {token2}"}

        # User 2 should not see User 1's task
        response = client.get("/tasks", headers=headers2)
        assert response.status_code == 200
        assert response.json() == []

        # User 2 should not be able to access User 1's task
        response = client.get(f"/tasks/{task_id}", headers=headers2)
        assert response.status_code == 404
