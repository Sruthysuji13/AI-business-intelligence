from fastapi import FastAPI  # type: ignore[import]
from fastapi.middleware.cors import CORSMiddleware  # type: ignore[import]
from api.upload import router as upload_router
from api.profile import router as profiler_router
from api.statistics import router as statistics_router
from api.cleaning import router as cleaning_router
from api.correlation import router as correlation_router
# from api.feature_engineering import router as feature_engineering_router
from api.visualization import router as visualization_router
from api.ml import router as ml_router

app = FastAPI(
    title="AI Business Intelligence API",
    version="1.0.0"
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:4200"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(upload_router)
app.include_router(profiler_router)
app.include_router(statistics_router)
app.include_router(cleaning_router)
app.include_router(correlation_router)
# app.include_router(feature_engineering_router)
app.include_router(visualization_router)
app.include_router(ml_router)

@app.get("/")
def home():
    return {
        "message": "Welcome to AI Business Intelligence API 🚀"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "server": "running"
    }