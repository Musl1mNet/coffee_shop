# ⚡ Coffee Shop API

This project is a scalable and asynchronous backend application built with **FastAPI**. It includes powerful features such as JWT-based authentication, PostgreSQL database with SQLAlchemy ORM, background task processing with Celery, and periodic task scheduling using Celery Beat. Everything is containerized using Docker for easy development and deployment.

---

## 🚀 Features

- 🚦 **JWT Authentication** – Secure login and route protection
- ⚡ **FastAPI** – High-performance, modern Python web framework
- 🧠 **PostgreSQL** – Powerful relational database
- 🧱 **SQLAlchemy + Alembic** – ORM and database migrations
- ⏱ **Celery + Celery Beat** – Background and scheduled task management
- 🐳 **Docker** – Full containerized development
- 📚 **Auto-generated API docs** – Swagger and ReDoc out of the box

---

## 📦 Tech Stack

| Tool        | Description                       |
| ----------- | --------------------------------- |
| FastAPI     | Async Web Framework               |
| PostgreSQL  | Primary Relational Database       |
| SQLAlchemy  | ORM for Python                    |
| Alembic     | Database Migrations               |
| Pydantic    | Data Validation                   |
| Celery      | Background Task Queue             |
| Celery Beat | Scheduler for Periodic Tasks      |
| Docker      | Containerization                  |
| Redis       | Celery Message Broker             |
| JWT         | Secure Token-based Authentication |

---

## 🛠️ Installation (Local Development)

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/your-project.git
cd your-project
```

### 2. Create .env file in project folder

Use .env.example file and fill your .env file

```bash
> .env
```

### 3. Build and Start the Containers

```bash
docker-compose up --build -d
```

### 4. [Open docs](https://127.0.0.1:8000)

## 🔐 Authentication

- Token-based authentication using JWT

- Secure /login and /register routes

- Token auto-expiration and refresh support

## 📄 API Documentation

Once running, you can access the API documentation at:

- Swagger UI

- ReDoc

## 🔁 Background Tasks

You can run asynchronous and periodic tasks with Celery

## 🗂️ Project Structure

```graphql
app/
├── api/                 # API routes
├── core/                # Configuration, Celery setup
├── db/                  # Database connection setup
├── deps/                # Dependency injections
├── interface/           # Interfaces for repository
├── models/              # Database models
├── repository/          # Repositories for working database
├── schemas/             # Pydantic models for validation
├── services/            # Business logics
├── tasks/               # Celery tasks
├── celery_config.py     # Celery configuration
├── main.py              # App entrypoint
.env                     # Project environment
.env.example             # Project environment example to fill the .env file
entypoints/              # docker compose services entrypoint
requirements.txt         # Required packages
Dockerfile               # Project Docker configuration
docker-compose.yml       # Docker compose configuration
```

## ✅ Todos

- [x] Implement role-based access (Admin ↔ User)
- [x] Setup Celery + Beat for background tasks
- [x] Auto-generate Swagger docs
- [ ] Write unit tests
- [ ] Add CI/CD pipeline
- [ ] Deploy to production

## 🧑‍💻 Author

Aminov Boburbek
GitHub: @Musl1mNet
Email: a.boburbek12@gmail.com
# coffee_shop
