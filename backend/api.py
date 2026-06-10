from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.config import API_TITLE, API_VERSION
from backend.routers import analytics, import_data, pipeline, pokemon

app = FastAPI(title=API_TITLE, version=API_VERSION)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def health_check():
    return {
        "status": "ok",
        "message": "PokéData Hub API is running with PostgreSQL."
    }


app.include_router(pokemon.router)
app.include_router(import_data.router)
app.include_router(analytics.router)
app.include_router(pipeline.router)
