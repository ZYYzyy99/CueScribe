"""Local storage layer for Course Profiles and Session Records."""

from typing import List, Optional
from backend.schemas import CourseProfile, CourseProfileCreate, SessionRecord


class LocalStorage:
    """File-based / SQLite local persistence (scaffold)."""

    def list_courses(self) -> List[CourseProfile]:
        # TODO: Load all course profiles from data/courses/
        raise NotImplementedError("Course listing not implemented yet.")

    def create_course(self, payload: CourseProfileCreate) -> CourseProfile:
        # TODO: Persist a new course profile JSON
        raise NotImplementedError("Course creation not implemented yet.")

    def get_course(self, course_id: str) -> Optional[CourseProfile]:
        # TODO: Load a single course profile by ID
        raise NotImplementedError("Course lookup not implemented yet.")

    def update_course_keywords(self, course_id: str, new_keywords: List[str]) -> CourseProfile:
        # TODO: Merge newly extracted slide terms into the course glossary
        raise NotImplementedError("Glossary update not implemented yet.")

    def list_sessions(self, course_id: Optional[str] = None) -> List[SessionRecord]:
        # TODO: List lecture sessions, optionally filtered by course_id
        raise NotImplementedError("Session listing not implemented yet.")

    def get_session(self, session_id: str) -> Optional[SessionRecord]:
        # TODO: Load a lecture session (metadata, transcript segments, notes)
        raise NotImplementedError("Session lookup not implemented yet.")


storage = LocalStorage()
