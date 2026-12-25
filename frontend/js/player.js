/**
 * Dual-pane audio playback & timestamp traceback controller (scaffold).
 *
 * Planned behavior:
 * - Clicking a [[MM:SS]] cue badge in AI Notes seeks <audio> to `seconds` and plays.
 * - Scrolls and highlights the matching raw transcript segment in the right pane.
 * - Syncs transcript highlight while audio plays via `timeupdate`.
 */

export function initPlayer() {
  // TODO: Wire #audio-player, #notes-container, and #transcript-container
}

export function seekToTimestamp(seconds) {
  const audio = document.getElementById("audio-player");
  if (!audio) return;
  audio.currentTime = seconds;
  audio.play().catch(() => {});
}
