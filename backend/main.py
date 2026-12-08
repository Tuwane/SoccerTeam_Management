from fastapi import FastAPI
from routers.players import router as players_router
from routers.weather_route import router as weather_router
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
    
