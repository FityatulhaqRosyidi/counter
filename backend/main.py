from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Counter API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

counter = {
    "value": 0
}

@app.get("/")
def root():
    return {"message": "App Running"}

@app.get("/counter")
def get_counter():
    return counter 

@app.post("/counter/increment")
def increment_counter():
    counter["value"] += 1
    return counter 

@app.post("/counter/decrement")
def decrement_counter():
    counter["value"] -= 1
    return counter

@app.post("/counter/reset")
def reset_counter():
    counter["value"] = 0
    return counter




