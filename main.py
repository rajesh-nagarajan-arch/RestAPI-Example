from fastapi import FastAPI

app = FastAPI(title="My First FastAPI App")


@app.get("/")
def read_root():
    return {"message": "Hello, FastAPI"}


@app.get("/greet/{name}")
def greet(name: str):
    return {"message": f"Hello, {name}!"}


@app.get("/square")
def square(number: int = 2):
    return {"number": number, "square": number * number}
