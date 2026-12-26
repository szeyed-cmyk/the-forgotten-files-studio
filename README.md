# The Forgotten Files Studio

AI-assisted faceless YouTube documentary production system for historical mysteries.

**Channel**: The Forgotten Files  
**Tagline**: History Has Secrets. We Uncover Them.

## Features (Phased)

- **Phase 1 (Current)**: Project structure, configuration, research document management, storyboard JSON validation, asset management.
- Research collection and fact checking (human-approved)
- Original script and storyboard generation
- Narration management (import or TTS)
- Video assembly with FFmpeg + MoviePy
- Subtitles (Whisper optional)
- Thumbnails and YouTube SEO metadata
- Shorts extraction

## Quick Start

### Prerequisites
- Python 3.10+
- FFmpeg installed and on PATH (`ffmpeg -version`)
- Git

### Installation
```bash
git clone <your-repo>
cd the-forgotten-files-studio
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env               # Edit if using optional paid services
```

### First Project: Mary Celeste
```bash
# Validate the storyboard
python -m scripts.storyboard validate projects/mary_celeste/storyboard.json

# Check project assets
python -m research.source_manager list projects/mary_celeste

# (Future) Render video
# python -m video.video_builder render projects/mary_celeste
```

## Project Structure
```
the-forgotten-files-studio/
├── CLAUDE.md                 # Instructions for Claude Code
├── README.md
├── requirements.txt
├── config/                   # YAML channel, branding, video settings
├── research/                 # Source collection & fact checking
├── scripts/                  # Script writer, storyboard, SEO
├── voice/                    # Narration manager
├── video/                    # Video builder, subtitles, thumbnails
├── projects/
│   └── mary_celeste/         # First documentary
│       ├── research.md
│       ├── script.md
│       ├── storyboard.json
│       └── ...
├── assets/                   # Shared media (music, fonts, images)
├── output/                   # Final videos (gitignored)
└── tests/
```

## Development Phases

| Phase | Goal | Result |
|-------|------|--------|
| 1 | Setup + research + storyboard validation | Working project skeleton |
| 2 | Research + script system | Original documentary scripts |
| 3 | Storyboard + image prompts | Visual production plan |
| 4 | Narration + subtitles | Complete audio |
| 5 | FFmpeg video renderer | Finished documentary |
| 6 | Thumbnail + SEO | Upload package |
| 7 | Shorts generator | Additional content |

**Milestone**: Successfully render one complete Mary Celeste video before building advanced automation.

## Free vs Paid
All paid services (ElevenLabs, Stability AI, OpenAI, etc.) are optional. The system is designed to work with:
- Manual research
- Imported narration (MP3/WAV)
- Manually generated or free AI images
- Local FFmpeg rendering

## Important Rules
- Never invent historical facts.
- Human approval required for research before scripting.
- Do not commit generated media or secrets.
- Incremental development only.

## License
MIT (recommended for open tools). Check individual dependencies.
