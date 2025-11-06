from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware

from system_metrics import get_cpu_usage, get_ram_usage, get_uptime

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/front", StaticFiles(directory="front"), name="front")

@app.get("/api/stats")
def stats():
    return {
        "cpu": get_cpu_usage(),
        "ram": get_ram_usage(),
        "uptime": get_uptime()
    }

@app.get("/")
def main_page():
    return FileResponse("front/dashboard.html")
