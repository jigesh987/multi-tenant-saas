# Multi-Tenant SaaS Backend

A FastAPI-based multi-tenant Software as a Service (SaaS) application with organization management, user authentication, and project management capabilities.

## Features

- **User Authentication**: JWT-based authentication with secure password hashing
- **Multi-Tenant Architecture**: Organization-based tenant isolation
- **Role-Based Access Control**: Membership roles and permissions
- **Project Management**: Create and manage projects within organizations
- **RESTful API**: Clean, documented API endpoints
- **Database Integration**: SQLAlchemy ORM with MySQL support

## Tech Stack

- **Backend**: FastAPI (Python)
- **Database**: MySQL with SQLAlchemy ORM
- **Authentication**: JWT tokens with python-jose
- **Password Hashing**: bcrypt
- **CORS**: Configured for frontend integration

## Project Structure

```
backend/
├── app/
│   ├── core/
│   │   └── security.py          # Security utilities (JWT, password hashing)
│   ├── crud/                    # Database operations
│   │   ├── member.py
│   │   ├── membership.py
│   │   ├── organization.py
│   │   └── project.py
│   ├── models/                  # SQLAlchemy models
│   │   ├── user.py
│   │   ├── organization.py
│   │   ├── membership.py
│   │   └── project.py
│   ├── routers/                 # API endpoints
│   │   ├── auth.py
│   │   ├── member.py
│   │   ├── organization.py
│   │   └── project.py
│   ├── schemas/                 # Pydantic schemas
│   │   ├── auth.py
│   │   ├── member.py
│   │   ├── membership.py
│   │   ├── organization.py
│   │   └── project.py
│   ├── database.py              # Database configuration
│   ├── dependencies.py          # FastAPI dependencies
│   └── main.py                  # Application entry point
├── .env                         # Environment variables
├── .gitignore
└── requirements.txt
```

## Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd multi-tenant-saas
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   venv\Scripts\activate  # Windows
   # source venv/bin/activate  # Linux/Mac
   ```

3. **Install dependencies**
   ```bash
   cd backend
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   
   Create a `.env` file in the backend directory:
   ```env
   DATABASE_URL=mysql+pymysql://username:password@localhost:3306/database_name
   SECRET_KEY=your-super-secret-key-here
   ```

5. **Set up MySQL database**
   - Create a MySQL database
   - Update the `DATABASE_URL` in `.env` with your database credentials

6. **Run the application**
   ```bash
   uvicorn app.main:app --reload
   ```

The API will be available at `http://localhost:8000`

## API Documentation

Once the server is running, you can access:
- **Interactive API docs**: `http://localhost:8000/docs`
- **ReDoc documentation**: `http://localhost:8000/redoc`

## API Endpoints

### Authentication
- `POST /auth/register` - Register a new user
- `POST /auth/login` - User login

### Organizations
- `GET /organizations/` - List user's organizations
- `POST /organizations/` - Create new organization
- `GET /organizations/{org_id}` - Get organization details
- `PUT /organizations/{org_id}` - Update organization
- `DELETE /organizations/{org_id}` - Delete organization

### Members
- `GET /organizations/{org_id}/members` - List organization members
- `POST /organizations/{org_id}/members` - Add member to organization
- `DELETE /organizations/{org_id}/members/{user_id}` - Remove member

### Projects
- `GET /organizations/{org_id}/projects` - List organization projects
- `POST /organizations/{org_id}/projects` - Create new project
- `GET /projects/{project_id}` - Get project details
- `PUT /projects/{project_id}` - Update project
- `DELETE /projects/{project_id}` - Delete project

## Authentication

The API uses JWT (JSON Web Tokens) for authentication. Include the token in the Authorization header:

```
Authorization: Bearer <your-jwt-token>
```

## Database Models

### User
- `id`: Primary key
- `email`: Unique user email
- `password`: Hashed password

### Organization
- `id`: Primary key
- `name`: Organization name
- `owner_id`: Foreign key to User

### Membership
- `id`: Primary key
- `user_id`: Foreign key to User
- `organization_id`: Foreign key to Organization
- `role`: User role in organization

### Project
- `id`: Primary key
- `name`: Project name
- `organization_id`: Foreign key to Organization

## Security Features

- Password hashing using bcrypt
- JWT token-based authentication
- Role-based access control
- Organization-level data isolation
- CORS configuration for frontend integration

## Development

### Running in Development Mode
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Environment Variables
- `DATABASE_URL`: MySQL connection string
- `SECRET_KEY`: JWT signing secret (use a strong, random key in production)

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License.