from fastapi import FastAPI
from app.api.urls import router as urls_router
from app.api.redirect import router as redirect_router
from app.api.health import router as health_router
from fastapi.middleware.cors import CORSMiddleware
app=FastAPI(
    title="URL SHORTENER API",
    description="A simple URL shortener API.",
    version="1.0.0"
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(health_router)
app.include_router(urls_router)
app.include_router(redirect_router)
#TELLS FASTAPI TO HANDLE THE HTTP GET REQUESTS(ROUTE DECORATOR)
@app.get("/")
def root():
    return{
        "message":"Welcome to the URL Shortener API"
    }