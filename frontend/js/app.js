/**
 * CueScribe frontend entrypoint (zero-build ES modules).
 */

import { getSystemStatus } from "./api.js";
import { initCoursesPanel } from "./courses.js";
import { initPlayer } from "./player.js";

async function bootstrap() {
  initCoursesPanel();
  initPlayer();

  try {
    const status = await getSystemStatus();
    const el = document.getElementById("system-status");
    if (el) {
      el.textContent = `${status.asr_engine} (${status.whisper_device}) · v${status.version}`;
    }
  } catch (err) {
    console.warn("Unable to reach CueScribe backend:", err);
  }
}

bootstrap();
