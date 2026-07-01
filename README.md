# Café Aizawl Backend

Python REST API for the [Café Aizawl](../frontend/) website. Serves menu items, site content, and contact form submissions — matching the data currently hardcoded in the frontend.

## Stack

- **FastAPI** — async web framework with OpenAPI docs
- **SQLAlchemy 2** — ORM and database layer
- **SQLite** by default (swap `DATABASE_URL` for PostgreSQL in production)
- **Pydantic** — request/response validation

## Quick start

```bash
cd backend
python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS / Linux
source .venv/bin/activate

pip install -r requirements.txt
cp .env.example .env
python -m app.run
```

API: http://localhost:8000  
Interactive docs: http://localhost:8000/docs

## API endpoints

### Public

| Method | Path | Description |
|--------|------|-------------|
| `GET` | `/api/health` | Health check |
| `GET` | `/api/menu` | List menu items (`?available_only=true`) |
| `GET` | `/api/menu/{id}` | Single menu item |
| `GET` | `/api/site` | Business info, about content, hours, contact |
| `POST` | `/api/contact` | Submit contact form |

**Contact form body:**

```json
{
  "name": "Jane Doe",
  "email": "jane@example.com",
  "message": "I'd like to book a table.",
  "source": "visit"
}
```

`source` is `"visit"` or `"contact"` (matches the two forms on the frontend).

### Admin (requires `X-API-Key` header)

Set `ADMIN_API_KEY` in `.env`, then pass it as `X-API-Key: your-key`.

| Method | Path | Description |
|--------|------|-------------|
| `POST` | `/api/menu` | Create menu item |
| `PATCH` | `/api/menu/{id}` | Update menu item |
| `DELETE` | `/api/menu/{id}` | Delete menu item |
| `GET` | `/api/contact/messages` | List contact messages |
| `GET` | `/api/contact/messages/{id}` | Get message |
| `PATCH` | `/api/contact/messages/{id}` | Update message status |
| `PATCH` | `/api/site` | Update site settings |

## Frontend integration

Point the frontend at the API (e.g. `VITE_API_URL=http://localhost:8000`):

```ts
// Example: fetch menu
const res = await fetch(`${import.meta.env.VITE_API_URL}/api/menu`);
const { items } = await res.json();

// Example: submit contact form
await fetch(`${import.meta.env.VITE_API_URL}/api/contact`, {
  method: "POST",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify({ name, email, message, source: "contact" }),
});
```

CORS is preconfigured for `http://localhost:5173` (Vite dev server). Add more origins in `.env` via `CORS_ORIGINS`.

## Configuration

| Variable | Default | Description |
|----------|---------|-------------|
| `DATABASE_URL` | `sqlite:///./cafe_aizawl.db` | SQLAlchemy database URL |
| `CORS_ORIGINS` | localhost:5173,3000 | Comma-separated allowed origins |
| `ADMIN_API_KEY` | _(empty)_ | API key for admin routes |
| `DEBUG` | `true` | Enable auto-reload |
| `PORT` | `8000` | Server port |

## Project layout

```
backend/
├── app/
│   ├── main.py          # FastAPI app factory
│   ├── config.py        # Settings from environment
│   ├── database.py      # SQLAlchemy engine & session
│   ├── seed.py          # Initial data from frontend
│   ├── dependencies.py  # Admin auth
│   ├── models/          # Database models
│   ├── schemas/         # Pydantic schemas
│   ├── routers/         # API route handlers
│   └── services/        # Shared business logic
├── requirements.txt
└── .env.example
```

On first startup, the database is created and seeded with the same menu and site content as the frontend.
