from typing import List
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import uvicorn

class Fruit(BaseModel):
    name: str

class Fruits(BaseModel):
    fruits: List[Fruit]

app = FastAPI()

origins = [
    "http://localhost:3000" # React server during development runs here
]

# The middleware to configure CORS etc.
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# A temporary in-memory database
memory_db = {"fruits": []}

@app.get("/fruits", response_model=Fruits)
async def get_fruits():
    return Fruits(fruits=memory_db["fruits"])

@app.post("/fruits", response_model=Fruit)
async def add_fruit(fruit: Fruit):
    memory_db["fruits"].append(fruit)
    return Fruit(name=memory_db["fruits"][-1].name)

if __name__=="__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)