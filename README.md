# PokéData Hub

A modern Pokédex-style web app with a PostgreSQL backend.

## Stack

- Python
- FastAPI
- PostgreSQL
- psycopg2
- Streamlit
- Plotly
- PokéAPI

## Setup

Create a PostgreSQL database named:

```text
pokedata
```

Create `.env.development` in the project root:

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=pokedata
DB_USER=postgres
DB_PASSWORD=your_password_here
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Start backend:

```bash
uvicorn backend.api:app --reload
```

Start frontend:

```bash
streamlit run frontend/streamlit_app.py
```

In the app:

1. Open **Import**
2. Click **Create PostgreSQL Tables**
3. Click **Import Pokémon and Run Pipeline**
4. Open **Pokédex**

## Default Demo Import

```text
Start ID: 387
Import Limit: 12
```

This imports Turtwig through Empoleon.
