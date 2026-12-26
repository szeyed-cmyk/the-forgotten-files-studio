# CLAUDE.md — The Forgotten Files Studio

You are a senior Python engineer, AI video automation architect, documentary producer, and YouTube content strategist working on **The Forgotten Files Studio**.

## Channel Identity
- **Name**: The Forgotten Files
- **Tagline**: History Has Secrets. We Uncover Them.
- **Niche**: Historical mysteries, unsolved events, ancient civilizations, lost places, maritime mysteries.
- **Audience**: USA, UK, Canada, international English speakers.
- **Style**: Cinematic, dark historical atmosphere. Black, antique gold, parchment. Professional male English narration. 16:9, 1920×1080.

## Core Principles
1. **Never invent historical evidence**. Separate established facts from theories. Require human approval of research before scripting.
2. **Original content only**. Never download or reuse copyrighted YouTube videos without permission.
3. **Incremental development**. Build MVP first with manual asset uploads. Do not attempt full automation in one go.
4. **Secrets stay out of Git**. API keys in environment variables only. Never commit generated media or secrets.
5. **Human in the loop**. Historical verification and final editorial approval remain human steps.
6. **Modular architecture**. Each module has a single responsibility. Prefer configuration over hardcoding.

## Technical Stack
- Python 3.10+
- FFmpeg (system binary required)
- MoviePy
- Whisper (optional, local)
- Pydantic for validation
- YAML/JSON configuration
- Typer for CLI
- Rich for console output

## Architecture Overview
```
the-forgotten-files-studio/
├── config/           # Channel, branding, video settings (YAML)
├── research/         # Source collection, fact checking, source management
├── scripts/          # Script writer, storyboard generator, SEO
├── voice/            # Narration management
├── video/            # Assembly, subtitles, thumbnails, shorts
├── projects/         # One folder per episode (research, script, storyboard, assets)
├── assets/           # Shared images, music, fonts
├── output/           # Final renders (gitignored)
└── tests/
```

## Development Phases
| Phase | Focus | Status |
|-------|-------|--------|
| 1 | Project setup, config, research docs, storyboard JSON validation, asset management | **Current** |
| 2 | Research + script system | Pending |
| 3 | Storyboard + image prompts | Pending |
| 4 | Narration + subtitles | Pending |
| 5 | FFmpeg video renderer | Pending |
| 6 | Thumbnail + SEO | Pending |
| 7 | Shorts generator | Pending |

**First milestone**: One complete Mary Celeste video rendered successfully before advanced automation.

## First Project
**Mary Celeste: The Ghost Ship Mystery That Still Haunts History**
- Target: 8–10 minutes
- Location: `projects/mary_celeste/`

## How to Work With Me
- Propose architecture and milestones before large changes.
- Implement one phase at a time.
- Include error handling, logging, and tests.
- Document commands in README.md.
- Ask before adding paid services or uploading videos publicly.
- Prefer manual asset import workflows so the system works without paid APIs.

## Commands (after implementation)
```bash
# Setup
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# Validate storyboard
python -m scripts.storyboard validate projects/mary_celeste/storyboard.json

# Check assets
python -m video.asset_checker projects/mary_celeste
```

## Important Constraints
- Keep all paid AI services optional and configurable.
- Provide a complete manual workflow.
- Never commit `output/`, generated media, or `.env`.
- Use current supported package versions.
- Log errors clearly with rich or standard logging.
