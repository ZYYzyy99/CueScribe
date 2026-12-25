/**
 * Backend REST & SSE API client stubs for CueScribe.
 */

export async function getSystemStatus() {
  const res = await fetch("/api/system/status");
  return res.json();
}

export async function listCourses() {
  // TODO: GET /api/courses
  throw new Error("Not implemented yet.");
}

export async function extractCuesFromSlides(courseId, file) {
  // TODO: POST /api/courses/{courseId}/extract-cues
  throw new Error("Not implemented yet.");
}

export async function createSession(formData) {
  // TODO: POST /api/sessions
  throw new Error("Not implemented yet.");
}
