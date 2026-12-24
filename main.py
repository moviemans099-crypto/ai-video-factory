from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo
import json
import re

ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "output"
TOPICS_FILE = ROOT / "topics.txt"
TZ = ZoneInfo("Asia/Kolkata")

def slugify(value):
    return re.sub(r"[^a-zA-Z0-9]+", "-", value).strip("-").lower()[:55] or "video-project"

def choose_topic():
    topics = [x.strip() for x in TOPICS_FILE.read_text(encoding="utf-8").splitlines()
              if x.strip() and not x.lstrip().startswith("#")]
    if not topics:
        return "An interesting fact about the world"
    topic = topics.pop(0)
    topics.append(topic)
    TOPICS_FILE.write_text("\n".join(topics) + "\n", encoding="utf-8")
    return topic

def create_project():
    now = datetime.now(TZ)
    topic = choose_topic()
    folder = OUTPUT / f"{now:%Y-%m-%d}_{slugify(topic)}"
    folder.mkdir(parents=True, exist_ok=True)
    brief = f"""# {topic}

Created: {now:%d %B %Y, %I:%M %p} India time
Target: 80–100 seconds | Vertical 9:16 | Reels + Shorts
Style: cinematic anime-inspired explainer | Language: Hindi

## Writing brief
Write an original, accurate 80–100 second spoken-Hindi video script about **{topic}**.
Start with a truthful 2–3 second hook. Explain the background, 3–4 key beats,
a satisfying takeaway and a short outro. Use simple sentences. Do not invent facts,
quotes, dates or sources. Add scene-by-scene visual prompts with consistent art direction.
Avoid copyrighted characters, logos and unlicensed footage.

## Scene checklist
- [ ] Hook
- [ ] Establishing shot
- [ ] Main point 1
- [ ] Main point 2
- [ ] Main point 3
- [ ] Ending / call to action

## Assets
Place owned/licensed images in assets/images and narration/music in assets/audio.
"""
    (folder / "PROJECT_BRIEF.md").write_text(brief, encoding="utf-8")
    (folder / "assets" / "images").mkdir(parents=True, exist_ok=True)
    (folder / "assets" / "audio").mkdir(parents=True, exist_ok=True)
    (folder / "project.json").write_text(json.dumps({
        "topic": topic, "created_at": now.isoformat(),
        "target_seconds": 90, "aspect_ratio": "9:16",
        "status": "brief_created_needs_script_and_assets"
    }, indent=2), encoding="utf-8")
    print(f"Created project: {folder}")

if __name__ == "__main__":
    OUTPUT.mkdir(exist_ok=True)
    create_project()
