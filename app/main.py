import os
from fastapi import FastAPI

app_name = os.getenv("APP_NAME", "FastAPI App")
app_version = os.getenv("APP_VERSION", "1.0.0")

app = FastAPI(app_name, version=app_version)


@app.get("/")
def read_root():
    return {"message": f"Hello from {app_name}!", "version": app_version}


@app.get("/items/{item_id}")
def read_item(item_id: int, q: str = ""):
    return {"item_id": item_id, "query": q, "app": app_name}
