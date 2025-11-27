"""FastAPI application entry point and middleware configuration."""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

from routes import router

# Initialize FastAPI app
app = FastAPI()

# CORS configuration for React development server
origins = [
    "http://localhost:3000"  # React server during development runs here
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include route modules
app.include_router(router)


if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)