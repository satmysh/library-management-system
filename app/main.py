from fastapi import FastAPI

app = FastAPI(title="Library Management System")

@app.get("/")
def hello() -> dict[str, str]:
    return {"message": "Hello, World!"}