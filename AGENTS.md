# Vaibhav's GitHub Profile - Documentation

## Overview

This repository contains a custom-designed GitHub profile with animated SVG graphics, terminal-style cards, and automated asset generation.

## Design Concept

- **Visual Identity**: Dark graphite backgrounds with red/white accents and neon green highlights
- **Aesthetic**: Developer terminal aesthetics with premium minimalism
- **Theme**: "An engineer exploring the intersection of intelligence, computation, robotics and software"

## Repository Structure

```
vaibhavy06/
├── README.md              # Main profile README
├── assets/                # Main SVG assets
│   ├── hero.svg          # Animated hero banner
│   ├── terminal.svg      # Terminal-style introduction
│   └── contribution.svg  # Contribution activity visualization
├── profile/              # Profile cards
│   ├── about.svg         # About me card
│   ├── skills.svg        # Tech stack visualization
│   ├── research.svg      # Research interests with neural network
│   ├── achievements.svg  # Achievements and competitive programming
│   ├── social.svg        # Social links
│   ├── footer.svg        # Animated footer
│   └── project-*.svg     # Featured project cards
├── scripts/              # Generation scripts
│   ├── generate_svgs.py  # Main SVG generator
│   └── validate_assets.py # Asset validation script
└── .github/
    └── workflows/
        └── update-profile.yml  # Automated asset regeneration
```

## Generating Assets

To regenerate all SVG assets locally:

```bash
python scripts/generate_svgs.py
```

To validate assets:

```bash
python scripts/validate_assets.py
```

## GitHub Actions Automation

The profile graphics are automatically regenerated daily via GitHub Actions. The workflow:

- Runs every day at 00:00 UTC
- Can be manually triggered via `workflow_dispatch`
- Only commits if there are actual changes
- Uses `[skip ci]` to avoid unnecessary CI runs

## Color Palette

| Name | Hex Code | Usage |
|------|----------|-------|
| bg_dark | #0d1117 | Main background |
| bg_card | #161b22 | Card background |
| bg_lighter | #21262d | Lighter card elements |
| border | #30363d | Borders and dividers |
| text_primary | #c9d1d9 | Primary text |
| text_secondary | #8b949e | Secondary text |
| accent_red | #ff6b6b | Red accents |
| accent_green | #3fb950 | Green highlights |
| accent_cyan | #58a6ff | Cyan accents |
| accent_purple | #a371f7 | Purple accents |
| accent_orange | #d29922 | Orange accents |

## Featured Projects

1. **SentinelX** - Cybersecurity Monitoring & Real-Time Threat Detection Platform
2. **ParkSense** - Real-Time Smart Campus Parking Slot Tracker
3. **Scalable API** - Production-ready microservices backend with FastAPI
4. **WebShield** - Full-stack website security scanner

## Modifying the Profile

### To add a new project card:

1. Add the project to the `projects` list in `scripts/generate_svgs.py`
2. Run `python scripts/generate_svgs.py`
3. Add the new card to `README.md`

### To change colors:

Edit the `COLORS` dictionary in `scripts/generate_svgs.py`

### To modify content:

Edit the corresponding section in `scripts/generate_svgs.py`:
- `build_hero()` - Hero banner content
- `build_terminal()` - Terminal content
- `build_about()` - About section
- `build_skills()` - Skills/tech stack
- `build_research()` - Research interests
- `build_achievements()` - Achievements list
- `build_social()` - Social links

## Technical Notes

- All SVGs use SMIL animations (no JavaScript required for GitHub rendering)
- SVGs are optimized for GitHub's README rendering
- File sizes are kept reasonable for fast loading
- Animations are designed to be subtle and professional

## Attribution

Profile design inspired by modern developer aesthetics while maintaining original implementation.
