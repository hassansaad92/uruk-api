from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from api import router

app = FastAPI()
app.include_router(router, prefix="/api")

@app.get("/", response_class=HTMLResponse)
def index():
    with open("templates/index.html") as f:
        return f.read()
