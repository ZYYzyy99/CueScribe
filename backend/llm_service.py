"""Cloud LLM service (OpenAI-compatible) for cue extraction and note generation."""

from typing import List
from backend.schemas import CourseProfile, ExtractedCues, TranscriptSegment


class LLMService:
    """Handles two LLM workflows:
    1. Slide/PDF -> ASR keywords + concise course context.
    2. Raw timestamped transcript + course profile + goal -> structured notes with [[MM:SS]] anchors.
    """

    def extract_cues_from_slides(self, raw_slide_text: str, course_name: str) -> ExtractedCues:
        # TODO: Call OpenAI-compatible API to return JSON {asr_keywords, course_context}
        raise NotImplementedError("Slide cue extraction not implemented yet.")

    def generate_notes(
        self,
        segments: List[TranscriptSegment],
        course: CourseProfile,
        course_context: str,
        goal: str,
    ) -> str:
        # TODO:
        # 1. Format segments as `[MM:SS] text` inside <transcript> tags
        # 2. Inject course name, glossary, course_context, and user goal
        # 3. Require [[MM:SS]] citation anchors for dual-pane audio traceback
        raise NotImplementedError("Note generation not implemented yet.")


llm_service = LLMService()
