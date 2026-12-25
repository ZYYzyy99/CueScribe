"""Pydantic schemas for CueScribe courses, sessions, and transcripts."""

from typing import List, Optional
from pydantic import BaseModel, Field


class CourseProfileBase(BaseModel):
    name: str = Field(..., description="Course name, e.g. Machine Learning")
    subject: str = Field("", description="Discipline or subject area")
    language: str = Field("zh", description="Primary language: zh | en | auto")
    keywords: List[str] = Field(default_factory=list, description="Accumulated domain glossary")
    default_goal: str = Field("期末复习考点", description="Default note-taking goal")
    custom_prompt: str = Field("", description="Optional custom system instruction")


class CourseProfileCreate(CourseProfileBase):
    pass


class CourseProfile(CourseProfileBase):
    id: str
    created_at: str
    updated_at: str


class ExtractedCues(BaseModel):
    asr_keywords: List[str] = Field(default_factory=list, description="Terms injected into local ASR")
    course_context: str = Field("", description="Concise lecture outline for LLM correction")


class TranscriptSegment(BaseModel):
    id: int
    start: float
    end: float
    text: str


class SessionRecord(BaseModel):
    id: str
    course_id: str
    title: str
    audio_filename: str
    course_context: str = ""
    goal: str = ""
    status: str = "pending"  # pending | transcribing | summarizing | completed | failed
    segments: List[TranscriptSegment] = Field(default_factory=list)
    notes_markdown: str = ""
    created_at: str
