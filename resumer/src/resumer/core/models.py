from typing import List, Optional, Dict, Any
from pydantic import BaseModel
from datetime import datetime

class JobRequirement(BaseModel):
    """Represents a job requirement extracted from job description."""
    skill: str
    importance: float  # 0.0 to 1.0
    category: str  # 'technical', 'soft', 'experience', 'education'

class JobAnalysis(BaseModel):
    """Complete analysis of a job description."""
    title: str
    company: str
    requirements: List[JobRequirement]
    keywords: List[str]
    experience_level: str  # 'entry', 'mid', 'senior', 'executive'
    industry: str
    salary_range: Optional[str] = None
    location: str
    remote_friendly: bool = False
    created_at: datetime = datetime.now()

class Experience(BaseModel):
    """Work experience entry."""
    title: str
    company: str
    start_date: str
    end_date: Optional[str] = None
    description: List[str]
    skills: List[str]
    achievements: List[str]

class Education(BaseModel):
    """Education entry."""
    degree: str
    institution: str
    graduation_date: str
    gpa: Optional[float] = None
    relevant_courses: List[str] = []
    thesis: Optional[str] = None

class Project(BaseModel):
    """Project entry."""
    name: str
    description: str
    technologies: List[str]
    url: Optional[str] = None
    achievements: List[str]

class Resume(BaseModel):
    """Complete resume data structure."""
    personal_info: Dict[str, str]  # name, email, phone, etc.
    summary: str
    experience: List[Experience]
    education: List[Education]
    skills: List[str]
    projects: List[Project]
    certifications: List[str] = []
    languages: List[str] = []

class CoverLetter(BaseModel):
    """Cover letter structure."""
    company: str
    position: str
    hiring_manager: Optional[str] = None
    opening_paragraph: str
    body_paragraphs: List[str]
    closing_paragraph: str
    signature: str

