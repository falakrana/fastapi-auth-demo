# FastAPI Authentication System

A secure authentication API built with FastAPI, MongoDB, and JWT tokens. This project provides user registration, login, and protected route functionality with password hashing and token-based authentication.

## Features

- 🔐 User registration with email and password
- 🔑 JWT-based authentication
- 🛡️ Password hashing using bcrypt
- 🚪 Protected routes with OAuth2 password bearer tokens
- 📊 MongoDB database integration
- ⚡ Fast and asynchronous API with FastAPI
- 📝 Automatic API documentation (Swagger/OpenAPI)

## Technologies Used

- **FastAPI** - Modern, fast web framework for building APIs
- **MongoDB** - NoSQL database for user storage
- **PyMongo** - MongoDB driver for Python
- **JWT (python-jose)** - JSON Web Token implementation
- **bcrypt** - Password hashing library
- **Uvicorn** - ASGI server
- **Pydantic** - Data validation using Python type annotations
- **python-dotenv** - Environment variable management

## Prerequisites

- Python 3.8+
- MongoDB instance (local or cloud)
- pip (Python package manager)

## Installation

1. **Clone the repository** (or navigate to the project directory)

2. **Create a virtual environment** (recommended):
   ```bash
   python -m venv authEnv
   ```

3. **Activate the virtual environment**:
   - On Windows:
     ```bash
     authEnv\Scripts\activate
     ```
   - On macOS/Linux:
     ```bash
     source authEnv/bin/activate
     ```

4. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Configuration

1. **Create a `.env` file** in the root directory with the following variables:
   ```env
   MONGO_URI=your_mongodb_connection_string
   JWT_SECRET=your_secret_key_here
   ```

   Example:
   ```env
   MONGO_URI=mongodb://localhost:27017
   JWT_SECRET=your-super-secret-jwt-key-change-this-in-production
   ```

   **Note**: For production, use a strong, random secret key. You can generate one using:
   ```python
   import secrets
   print(secrets.token_urlsafe(32))
   ```

2. **Ensure MongoDB is running**:
   - If using local MongoDB, make sure the MongoDB service is running
   - If using MongoDB Atlas, use your connection string from the Atlas dashboard

## Running the Application

1. **Start the server**:
   ```bash
   python run.py
   ```
   
   Or using uvicorn directly:
   ```bash
   uvicorn app.main:app --reload
   ```

2. **Access the API**:
   - API Base URL: `http://localhost:8000`
   - Interactive API Documentation (Swagger): `http://localhost:8000/docs`
   - Alternative API Documentation (ReDoc): `http://localhost:8000/redoc`

## API Endpoints

### Authentication Endpoints

#### Register User
- **POST** `/auth/register`
- **Description**: Register a new user
- **Request Body**:
  ```json
  {
    "email": "user@example.com",
    "password": "yourpassword"
  }
  ```
- **Response**: 
  ```json
  {
    "message": "User registered successfully"
  }
  ```

#### Login
- **POST** `/auth/login`
- **Description**: Authenticate user and receive access token
- **Request Body**:
  ```json
  {
    "email": "user@example.com",
    "password": "yourpassword"
  }
  ```
- **Response**:
  ```json
  {
    "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
    "token_type": "bearer"
  }
  ```

### Protected Endpoints

#### Get User Profile
- **GET** `/users/profile`
- **Description**: Get current authenticated user's profile
- **Authentication**: Required (Bearer token)
- **Headers**:
  ```
  Authorization: Bearer <your_access_token>
  ```
- **Response**:
  ```json
  {
    "email": "user@example.com"
  }
  ```

### General Endpoints

#### Root
- **GET** `/`
- **Description**: API health check
- **Response**:
  ```json
  {
    "message": "FastAPI Auth Server Running"
  }
  ```

## Project Structure

```
Fastapi-auth/
│
├── app/
│   ├── core/
│   │   ├── config.py          # Configuration and environment variables
│   │   └── security.py        # Password hashing and JWT token functions
│   │
│   ├── database/
│   │   └── mongodb.py         # MongoDB connection and collections
│   │
│   ├── dependencies/
│   │   └── auth.py            # Authentication dependencies
│   │
│   ├── models/
│   │   └── user_model.py      # User data models/helpers
│   │
│   ├── routes/
│   │   ├── auth.py            # Authentication routes (register, login)
│   │   └── users.py           # User routes (protected)
│   │
│   ├── services/
│   │   └── user_service.py    # User business logic
│   │
│   └── main.py                # FastAPI application entry point
│
├── authEnv/                   # Virtual environment (not included in repo)
├── requirements.txt           # Python dependencies
├── run.py                     # Application runner script
└── README.md                  # Project documentation
```

## Usage Examples

### Register a New User

```bash
curl -X POST "http://localhost:8000/auth/register" \
     -H "Content-Type: application/json" \
     -d '{"email": "user@example.com", "password": "securepassword123"}'
```

### Login

```bash
curl -X POST "http://localhost:8000/auth/login" \
     -H "Content-Type: application/json" \
     -d '{"email": "user@example.com", "password": "securepassword123"}'
```

### Access Protected Route

```bash
curl -X GET "http://localhost:8000/users/profile" \
     -H "Authorization: Bearer YOUR_ACCESS_TOKEN_HERE"
```

## Security Features

- ✅ Passwords are hashed using bcrypt before storage
- ✅ JWT tokens with expiration (1 hour default)
- ✅ OAuth2 password bearer token authentication
- ✅ Secure password verification
- ✅ Environment variables for sensitive configuration

## Development

- The application uses auto-reload for development (enabled in `run.py`)
- API documentation is automatically generated and available at `/docs`
- All endpoints use Pydantic models for request/response validation

## License

This project is open source and available for use.

## Contributing

Feel free to fork this project and submit pull requests for any improvements.

## Notes

- Default JWT token expiration is set to 1 hour (configurable in `app/core/security.py`)
- MongoDB database name: `fastapi_auth`
- MongoDB collection name: `users`
- Make sure to keep your `.env` file secure and never commit it to version control
