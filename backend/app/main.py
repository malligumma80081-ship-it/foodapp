from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.db.database import engine
from app.models import models
from app.api.api import api_router

# Create database tables
try:
    print("Connecting to SQL database...")
    models.Base.metadata.create_all(bind=engine)
    print("Database tables verified.")
except Exception as e:
    print(f"Warning: Database initialization failed! ({e})")

app = FastAPI(title="Food Delivery System API")

# 1. CORS Middleware (Add early to ensure it wraps all routes/errors)
origins = [
    "http://localhost:3000",
    "http://127.0.0.1:3000",
    "http://192.168.1.148:3000",
    "http://192.168.1.148",
    "http://localhost:5500",
    "http://127.0.0.1:5500",
    "http://192.168.1.148:5500",
    "*"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 2. Simple Request Logger for Terminal
@app.middleware("http")
async def log_requests(request, call_next):
    print(f"LOG: {request.method} {request.url.path}")
    response = await call_next(request)
    return response

# 3. Routes
app.include_router(api_router, prefix="/api/v1")
app.include_router(api_router, prefix="/api") # Fallback

@app.get("/")
async def root():
    return {"message": "Welcome to Food Delivery System API", "status": "online"}

@app.get("/api/v1/debug")
async def debug_check():
    return {"routes": "v1 active"}
