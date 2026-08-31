from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from contextlib import asynccontextmanager

from src.api.dependencies import verify_credentials


# --- Life Span ---
@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application Life Span"""
    print("[Server] Initialising server...")
    # TODO
    # try:
    #     from src.llm import init_llm
    #     init_llm()
    # except Exception as e:
    #     print(f"[Server] LLM failed to start: {e}")
    print("[Server] Server Initiliasing succeeded")

    yield

    print("[Server] Server Connection Closed")


app = FastAPI(title="Job Seeker", description="AI Agent tool for job hunting", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Static Files and Templates
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")


@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    """Home Page"""
    return templates.TemplateResponse(request, "index.html", {})




    