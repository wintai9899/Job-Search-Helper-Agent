"""
API Pydantic Data Models
"""

from typing import Optional, List
from pydantic import BaseModel


class AskRequestModel(BaseModel):
    text: Optional[str] = None


class TaskCreate(BaseModel):
    """Create Task Model"""

    task_name: str
    keywords: List[str]
    location: Optional[str] = None
    platforms: List[str] = ["boss", "liepin", "zhaopin", "linkedin", "glassdoor", "indeed"]
    salary_min: Optional[int] = None
    salary_max: Optional[int] = None
    experience_years: Optional[str] = None
    education: Optional[str] = None
    max_pages: int = 3
    cron: Optional[str] = None
    description: Optional[str] = None
    enable_filter: bool = True
    filter_threshold: float = 0.5
    fetch_details: bool = True
    resume_id: Optional[str] = None


class TaskUpdate(BaseModel):
    """Task Update Model"""

    name: Optional[str] = None
    enabled: Optional[bool] = None
    keywords: Optional[List[str]] = None
    location: Optional[str] = None
    locations: Optional[List[str]] = None
    platforms: Optional[List[str]] = None
    salary_min: Optional[int] = None
    salary_max: Optional[int] = None
    max_pages: Optional[int] = None
    cron: Optional[str] = None
    resume_id: Optional[str] = None


class TaskRunOptions(BaseModel):
    """Task Run Model"""

    headless: bool = False


class ResumeInput(BaseModel):
    """Resume Input Model"""

    text: str
    name: Optional[str] = None


class SearchRequest(BaseModel):
    """Search Request Model"""

    keywords: List[str]
    location: Optional[str] = None
    platforms: List[str] = ["boss"]
    max_pages: int = 2
    enable_filter: bool = True
    filter_threshold: float = 0.5
    fetch_details: bool = True
    resume_id: Optional[str] = None


class BatchHideRequest(BaseModel):
    """Batch Hidden Request Model"""

    job_ids: List[str]
