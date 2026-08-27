"""
Configs
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# Load env vars
load_dotenv()

# Project root
PROJECT_ROOT = Path(__file__).parent.parent

# Data Directories
DATA_DIR = PROJECT_ROOT / "data"
RESUMES_DIR = DATA_DIR / "resumes"
JOBS_DIR = DATA_DIR / "jobs"
MATCHES_DIR = DATA_DIR / "matches"
STATES_DIR = DATA_DIR / "states"

# Database Path
DATABASE_PATH = DATA_DIR / "jobsearch.db"

# Check exists
for dir_path in [RESUMES_DIR, JOBS_DIR, MATCHES_DIR, STATES_DIR]:
    dir_path.mkdir(parents=True, exist_ok=True)

# LLM Config
LLM_PROVIDER = os.getenv("LLM_PROVIDER", "vertex_ai")  # vertex_ai / openai / anthropic
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
OPENAI_BASE_URL = os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1")

# Anthropic Config
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY", "")
# Pro Model
ANTHROPIC_MODEL = os.getenv("ANTHROPIC_MODEL", "claude-sonnet-5")
# Flash Model
ANTHROPIC_MODEL_FLASH = os.getenv("ANTHROPIC_MODEL_FLASH", "claude-haiku-4-5-20251001")

# Web Auth
WEB_USERNAME = os.getenv("WEB_USERNAME", "admin")
WEB_PASSWORD = os.getenv("WEB_PASSWORD", "admin123")

# Run config
RUN_HEADLESS = os.getenv("RUN_HEADLESS", "true").lower() == "true"
DEBUG_MODE = os.getenv("DEBUG_MODE", "false").lower() == "true"

# Config File
CONFIG_FILE = PROJECT_ROOT / "config.json"

PLATFORM_STATES = {
    "boss": STATES_DIR / "boss_state.json",
    "liepin": STATES_DIR / "liepin_state.json",
    "zhaopin": STATES_DIR / "zhaopin_state.json",
}

# Platform URLs
PLATFORM_URLS = {
    "boss": "https://www.zhipin.com",
    "liepin": "https://www.liepin.com",
    "zhaopin": "https://www.zhaopin.com",
}

# AI Prompts Directory
PROMPTS_DIR = Path(__file__).parent / "llm" / "prompts"
