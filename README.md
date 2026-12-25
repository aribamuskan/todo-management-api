# Todo Management API & TaskFlow Dashboard

A full-stack Todo Management application featuring a Streamlit dashboard, SQLAlchemy ORM, and PostgreSQL database. The application allows users to create, view, update, complete, reopen, and delete tasks through an interactive dashboard.

## 🚀 Live Demo

[Open TaskFlow Dashboard](https://todo-management-api-h2scil8jxyjzyxedaiw8oh.streamlit.app/)

## ✨ Features

- Create new tasks.
- View all tasks.
- Update existing tasks.
- Mark tasks as completed or reopen them.
- Delete tasks.
- Set task priorities: Low, Medium, High.
- Add task descriptions and due dates.
- Search and filter tasks.
- Persistent PostgreSQL database storage.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive dashboard |
| FastAPI | REST API backend |
| SQLAlchemy | ORM and database operations |
| Pydantic | Data validation |
| PostgreSQL | Production database |
| Neon | Managed PostgreSQL hosting |
| SQLite | Local development database |
| Git & GitHub | Version control |
| Streamlit Community Cloud | Application deployment |

## 🏗️ Architecture

The deployed application follows this architecture:

```text
       Streamlit Dashboard
                |
                v
        SQLAlchemy Service Layer
                |
                v
          Neon PostgreSQL
```

The project also includes a FastAPI backend with REST API routes.

## 📁 Project Structure

```text
todo-management-api/
│
├── backend/
│   └── app/
│       ├── database/
│       │   └── connection.py
│       ├── models/
│       │   └── todo.py
│       ├── routes/
│       │   └── todo.py
│       ├── schemas/
│       │   └── todo.py
│       ├── services/
│       │   └── todo_service.py
│       └── main.py
│
├── frontend/
│   ├── streamlit_app.py
│   └── requirements.txt
│
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Local Installation

### 1. Clone the repository

```bash
git clone https://github.com/aribamuskan/todo-management-api.git
```

### 2. Navigate to the project

```bash
cd todo-management-api
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure the database

Set your PostgreSQL connection string through the `DATABASE_URL` environment variable.

For local development, the application can use SQLite as a fallback.

Never commit database credentials or secrets to GitHub.

### 7. Run the Streamlit application

```bash
streamlit run frontend/streamlit_app.py
```

## ☁️ Deployment

The application is deployed using:

- Streamlit Community Cloud
- Neon PostgreSQL

The production database connection is configured through Streamlit Cloud Secrets using `DATABASE_URL`.

## 🔐 Security

- Database credentials are stored outside the source code.
- Environment variables are used for database configuration.
- Sensitive configuration files are excluded from version control.

## 🎯 Learning Outcomes

This project demonstrates practical experience with:

- Python application development.
- REST API fundamentals.
- FastAPI.
- SQLAlchemy ORM.
- Database integration.
- PostgreSQL.
- Pydantic validation.
- CRUD operations.
- Streamlit dashboard development.
- Cloud deployment.
- Git and GitHub workflows.

## 👩‍💻 Author

**Ariba Saleem**

BS Software Engineering Student

GitHub: [@aribamuskan](https://github.com/aribamuskan)

---

⭐ If you find this project useful, consider giving it a star!