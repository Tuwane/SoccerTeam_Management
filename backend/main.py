from fastapi import FastAPI
from routers.players import router as players_router
from routers.weather_route import router as weather_router
import time
from fastapi import Request
from database.connection import engine, Base
from database import models

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Players Management API",
    description="API for Mananging football players and team",
    version="1.0.0"
)

app.include_router(players_router)
app.include_router(weather_router)

@app.get("/")
async def home_page():
    return {
        "message":"Wellcome to Players Management API"
    }
    
#COREMiddleware CUSTOM REQUEST MONITORING MIDDLEWARE
@app.middleware("http")
async def monitor_requests(request: Request, call_next):
    
    start_time = time.time()
    
    response = await call_next(request)
    
    process_time = time.time() - start_time
    
    print("METHOD:", request.method)
    print("URL:", request.url.path)
    print("STATUS:", response.status_code)
    print("PROCESSING TIME:",process_time)
    
    return response
