from typing import Literal
from pydantic import BaseModel, Field

Priority = Literal["High", "Medium", "Low"]

class BulletRewrite(BaseModel):
    original: str
    improved: str
    reason: str

class ResumeAnalysis(BaseModel):
    match_score: int = Field(ge=0, le=100)
    summary: str
    strengths: list[str] = Field(min_length=1, max_length=8)
    missing_keywords: list[str] = Field(max_length=20)
    improvement_actions: list[str] = Field(min_length=1, max_length=10)
    bullet_rewrites: list[BulletRewrite] = Field(max_length=8)
    interview_talking_points: list[str] = Field(max_length=8)
    priority: Priority
