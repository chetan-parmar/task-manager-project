# Task Management Application

A full-stack Task Management Application built with **FastAPI** (Backend) and **React.js** (Frontend).

## Features

- **User Authentication**: JWT-based authentication system
- **Task Management**: Create, Read, Update, and Delete tasks
- **Responsive UI**: Mobile-friendly design
- **API Documentation**: Auto-generated Swagger/OpenAPI docs

## Project Structure

```
task-manager/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py          # FastAPI application entry point
│   │   ├── models.py        # SQLAlchemy models
│   │   ├── schemas.py       # Pydantic schemas
│   │   ├── crud.py          # Database operations
│   │   ├── auth.py          # JWT authentication
│   │   ├── database.py      # Database configuration
│   │   └── tests/           # Test suite
│   │       ├── __init__.py
│   │       ├── conftest.py
│   │       ├── test_auth.py
│   │       ├── test_tasks.py
│   │       └── test_main.py
│   ├── requirements.txt
│   └── requirements-dev.txt
├── frontend/
│   ├── public/
│   │   └── index.html
│   ├── src/
│   │   ├── pages/
│   │   │   ├── Login.js
│   │   │   ├── Register.js
│   │   │   └── Dashboard.js
│   │   ├── App.js
│   │   ├── index.js
│   │   ├── api.js
│   │   └── styles.css
│   └── package.json
└── README.md
```

## Backend Setup

### Prerequisites
- Python 3.8+
- pip

### Installation

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a virtual environment (recommended):
```bash
python -m venv venv
```

3. Activate the virtual environment:
- **Windows**:
```bash
venv\Scripts\activate
```
- **macOS/Linux**:
```bash
source venv/bin/activate
```

4. Install dependencies:
```bash
pip install -r requirements.txt
```

5. Run the FastAPI server:
```bash
python -m app.main
```

The backend server will start at `http://localhost:8000`

### Running Tests

1. Install test dependencies:
```bash
pip install -r requirements-dev.txt
```

2. Run all tests:
```bash
pytest app/tests/ -v
```

3. Run specific test files:
```bash
pytest app/tests/test_auth.py -v
pytest app/tests/test_tasks.py -v
```

4. Run tests with coverage:
```bash
pytest app/tests/ -v --cov=app
```

### API Documentation

Once the server is running, you can access:
- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

## Frontend Setup

### Prerequisites
- Node.js 16+
- npm or yarn

### Installation

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Start the React development server:
```bash
npm start
```

The frontend will start at `http://localhost:3000`

## API Endpoints

### Authentication

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/register` | Register a new user |
| POST | `/login` | Login and get JWT token |
| GET | `/me` | Get current user info |

### Tasks

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/tasks` | Get all tasks for logged-in user |
| POST | `/tasks` | Create a new task |
| GET | `/tasks/{task_id}` | Get a specific task |
| PUT | `/tasks/{task_id}` | Update a task |
| DELETE | `/tasks/{task_id}` | Delete a task |

### Request/Response Examples

#### Register User
```json
POST /register
{
  "name": "John Doe",
  "email": "john@example.com",
  "password": "password123"
}
```

#### Login
```json
POST /login
{
  "email": "john@example.com",
  "password": "password123"
}

Response:
{
  "access_token": "eyJhbGciOiJIUzI1NiIs...",
  "token_type": "bearer"
}
```

#### Create Task
```json
POST /tasks
Headers: Authorization: Bearer <token>

{
  "title": "Complete project",
  "description": "Finish the task manager app",
  "status": "Pending",
  "due_date": "2026-05-15T00:00:00"
}
```

## Environment Variables

### Backend
Create a `.env` file in the `backend` directory:
```env
SECRET_KEY=your-secret-key-here
DATABASE_URL=sqlite:///./taskmanager.db
```

### Frontend
Create a `.env` file in the `frontend` directory:
```env
REACT_APP_API_URL=http://localhost:8000
```

## Technologies Used

### Backend
- **FastAPI**: Modern, fast web framework for building APIs
- **SQLAlchemy**: ORM for database operations
- **SQLite**: Database (can be replaced with PostgreSQL)
- **python-jose**: JWT token handling
- **passlib**: Password hashing

### Frontend
- **React.js**: UI library
- **React Router**: Navigation
- **Axios**: HTTP client
- **CSS3**: Styling

## Running Both Servers

1. Start the backend server first (runs on port 8000)
2. Start the frontend server (runs on port 3000)
3. Open `http://localhost:3000` in your browser

## Features in Detail

### User Authentication
- Register with name, email, and password
- JWT-based login system
- Protected routes requiring authentication

### Task Management
- Create tasks with title, description, status, and due date
- View all tasks in a list format
- Update task details or status
- Delete tasks
- Mark tasks as complete/incomplete with checkbox

### UI Features
- Clean, modern interface
- Responsive design for mobile and desktop
- Form validation
- Error handling with user-friendly messages
- Loading states

## Notes

- The default SQLite database file (`taskmanager.db`) is created automatically in the backend directory
- JWT tokens expire after 30 minutes for security
- CORS is configured to allow requests from `http://localhost:3000`
