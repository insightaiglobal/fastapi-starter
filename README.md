## FastAPI Starter

### 📦 Tech Stack

- Python: `3.13.3`
- Backend: FastAPI + Uvicorn

### ⚙️ Setup

- `python3 -m venv venv`
- `source venv/bin/activate`
- `pip install -r requirements.txt`

### 🟢 Running

- Local: `sh run.sh`
- Production: `sh run_prod.sh`

### 🛠️ Scripts

- Update the installed packages: `sh update_requirements.sh`

### 🔄 Local Migration

Here is the scenario to create a new `tenants` table.

- Create the new file `tenant.py` inside the `app/database/models` folder.

```
from sqlalchemy import (
    Boolean,
    Column,
    String,
    Text,
    text,
)
from app.database.models.base import Base


class Tenant(Base):
    __tablename__ = "tenants"

    name = Column(String, nullable=False)
    domain = Column(Text)
    is_active = Column(Boolean, nullable=False, server_default=text("true"))

```

- Go to file `migrations/env.py`, import the `tenant` model to this line `from app.database.models import tenant`.
- Go to file `database/models/__init__.py`, add one more line `from app.database.models.tenant import Tenant`.
- Generate a new alembic revision by running this command `alembic revision --autogenerate -m "create tenants table"`.
- Review the generated file inside `migrations/versions` folder.
- Apply the migration file by running this command `alembic upgrade head`.
- Check the new `tenants` table in the database.

### 🔄 Production Migration

- Go to `.env` file, update `DATABASE_URL` value to the production connection string.
- Run this command `alembic upgrade head` to apply the new changes.

### 🗄️ Seed Database (Optional)
- From the root folder, run this command `sh seed.sh` to generate the seed data.