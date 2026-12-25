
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
    value = re.sub(r"[^a-zA-Z0-9]+", "-", value)
    return value.strip("-").lower()[:55] or "anime-video"


def choose_topic():
    if not TOPICS_FILE.exists():
        TOPICS_FILE.write_text(
            "The mystery of black holes\n"
            "How the human brain learns\n"
            "The future of artificial intelligence\n",
            encoding="utf-8"
        )

    topics = [
        line.strip()
        for line in TOPICS_FILE.read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.strip().startswith("#")
    ]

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

    script = f"""# 90-Second Hinglish Anime Video

## Topic: {topic}

**Format:** Vertical 9:16
**Style:** Cinematic anime
**Language:** Hinglish
**Target duration:** 90 seconds

## Narration Script

[0-10 sec] HOOK

"Kya aapne kabhi socha hai... {topic} ke peeche
aisi kaunsi baat chhupi hai jo bahut log nahi jaante?"

[10-22 sec] INTRODUCTION

"Aaj hum is topic ko simple language mein samjhenge.
Sabse pehle iska basic concept samajhna zaroori hai."

[22-40 sec] POINT 1

"[Yahan verified fact number 1 likhein.]
Iska matlab hai ki [simple Hinglish explanation]."

[40-58 sec] POINT 2

"[Yahan verified fact number 2 likhein.]
Aur yahi baat is topic ko interesting banati hai."

[58-74 sec] POINT 3

"[Yahan verified fact number 3 ya example likhein.]
Is example se concept aur clearly samajh aata hai."

[74-84 sec] PAYOFF

"Toh ab aap samajh gaye honge ki {topic}
itna interesting kyun hai."

[84-90 sec] OUTRO

"Aise hi interesting videos ke liye follow karein."

## Fact-check before recording

- Verify every factual statement.
- Add reliable sources for facts, dates and statistics.
- Replace every bracketed placeholder.
- Do not present unverified claims as facts.
"""

    scenes = [
        ("01 - HOOK", "A mysterious cinematic anime opening, dramatic camera push-in, glowing atmosphere, vertical 9:16."),
        ("02 - INTRO", "An original anime narrator character introducing the topic, cinematic background, vertical 9:16."),
        ("03 - POINT 1", f"Visual metaphor explaining the first concept of {topic}, detailed anime environment, vertical 9:16."),
        ("04 - POINT 2", f"A cinematic anime visualization of the second concept of {topic}, dynamic composition, vertical 9:16."),
        ("05 - POINT 3", f"An original anime scene showing an example related to {topic}, vertical 9:16."),
        ("06 - PAYOFF", "A dramatic reveal, beautiful cinematic lighting, emotional atmosphere, vertical 9:16."),
        ("07 - OUTRO", "The same original anime narrator character, calm ending shot, space for captions, vertical 9:16.")
    ]

    prompts = "# 7 Cinematic Anime Scene Prompts\n\n"
    prompts += "Keep the same original character design in every scene.\n"
    prompts += "No existing copyrighted characters, logos or studio imitation.\n\n"

    for title, description in scenes:
        prompts += f"## {title}\n{description}\n\n"

    subtitles = """1
00:00:00,000 --> 00:00:10,000
Kya aapne kabhi socha hai?

2
00:00:10,000 --> 00:00:22,000
Aaj hum is topic ko simple language mein samjhenge.

3
00:00:22,000 --> 00:00:40,000
[Point 1 narration yahan add karein.]

4
00:00:40,000 --> 00:00:58,000
[Point 2 narration yahan add karein.]

5
00:00:58,000 --> 00:01:14,000
[Point 3 narration yahan add karein.]

6
00:01:14,000 --> 00:01:24,000
Toh ab aap samajh gaye honge.

7
00:01:24,000 --> 00:01:30,000
Aise hi videos ke liye follow karein.
"""

    checklist = """# Production Checklist

- [ ] Verify all facts and sources.
- [ ] Complete the Hinglish narration script.
- [ ] Generate or select 7 original/licensed visuals.
- [ ] Keep character appearance consistent.
- [ ] Record or generate narration.
- [ ] Use licensed background music.
- [ ] Synchronize subtitles with actual narration.
- [ ] Edit in vertical 9:16 format.
- [ ] Review the complete video.
- [ ] Export and check the final 90-second video.
"""

    (folder / "SCRIPT_HINGLISH.md").write_text(script, encoding="utf-8")
    (folder / "SCENE_PROMPTS.md").write_text(prompts, encoding="utf-8")
    (folder / "SUBTITLES_DRAFT.srt").write_text(subtitles, encoding="utf-8")
    (folder / "PRODUCTION_CHECKLIST.md").write_text(checklist, encoding="utf-8")

    project = {
        "topic": topic,
        "created_at": now.isoformat(),
        "target_seconds": 90,
        "aspect_ratio": "9:16",
        "style": "cinematic anime",
        "language": "Hinglish",
        "status": "production_pack_created"
    }

    (folder / "project.json").write_text(
        json.dumps(project, indent=2, ensure_ascii=False),
        encoding="utf-8"
    )

    print(f"Created production pack: {folder}")


if __name__ == "__main__":
    OUTPUT.mkdir(exist_ok=True)
    create_project()
