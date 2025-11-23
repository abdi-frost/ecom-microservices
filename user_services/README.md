user_service/
│
├── venv/                      # Virtual environment (isolated Python packages)
├── app/                       # Main application code
│   ├── api/                   # FastAPI routers / controllers
│   │   └── v1/                # Versioned API (start with v1)
│   │       └── user_router.py # Routes for user-related endpoints
│   │
│   ├── core/                  # App core configs, settings, logging, constants
│   │   ├── config.py          # Pydantic settings & env loader
│   │   └── logging_config.py  # Optional logging setup
│   │
│   ├── db/                    # Database layer
│   │   ├── base.py            # Base ORM class for SQLAlchemy
│   │   └── session.py         # DB engine & session factory
│   │
│   ├── models/                # SQLAlchemy models (tables)
│   │   └── user.py            # User model class
│   │
│   ├── schemas/               # Pydantic schemas (request/response validation)
│   │   └── user.py            # UserCreate, UserRead, UserUpdate schemas
│   │
│   ├── services/              # Business logic layer (like NestJS services)
│   │   └── user_service.py    # User-related logic (create, update, auth)
│   │
│   ├── main.py                # FastAPI entrypoint
│   └── __init__.py
│
├── alembic/                   # Alembic migrations
│   ├── versions/              # Generated migration scripts
│   └── env.py                 # Alembic config
│
├── .env                       # Environment variables (DB URL, secrets)
├── requirements.txt           # All project dependencies
└── README.md
