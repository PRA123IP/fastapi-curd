# Employee CRUD API

A simple FastAPI application for creating, listing, retrieving, updating, and
deleting employees. Employee data is stored in PostgreSQL.

## Run

Create the PostgreSQL database `fashzora_booking`. Copy the example environment
file and set the connection URL in `.env`:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# Edit .env and replace <your-password> with your PostgreSQL password.
uvicorn app.main:app --reload
```

The `employees` table is created automatically when the application starts.
`.env` is ignored by Git; do not commit your real database credentials.

Open `http://127.0.0.1:8000/docs` to try the endpoints.

## Endpoints

| Method | Path | Purpose |
| --- | --- | --- |
| `POST` | `/employees` | Create an employee (`name`, `email`) |
| `GET` | `/employees` | List employees |
| `GET` | `/employees/{employee_id}` | Get one employee |
| `PUT` | `/employees/{employee_id}` | Replace an employee's `name` and `email` |
| `DELETE` | `/employees/{employee_id}` | Delete an employee |
