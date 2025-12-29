from fastapi import FastAPI

app = FastAPI(title="Dummy Public API")

@app.get("/")
def home():
    return {"message": "Railway Dummy API is running"}

@app.get("/users")
def users():
    return [
        {"id": 1, "name": "Rahul", "email": "rahul@test.com"},
        {"id": 2, "name": "Amina", "email": "amina@test.com"}
    ]

@app.get("/products")
def products():
    return [
        {"id": 101, "name": "Laptop", "price": 55000},
        {"id": 102, "name": "Mobile", "price": 22000}
    ]
