"""
generate_svgs.py
===============
Generates custom SVG graphics for vaibhavy06 GitHub profile.
Creates hero banner, terminal card, skills visualization, research section,
project cards, and contribution visualizations.

Run: python scripts/generate_svgs.py
"""

import os
import random
import math

# Configuration
USERNAME = "vaibhavy06"
DISPLAY_NAME = "Vaibhav Yadav"
ROLE = "AI/ML Engineer | Software Developer | Research Enthusiast"

# Color Palette - Dark graphite with red/white accents and neon green highlights
COLORS = {
    "bg_dark": "#0d1117",
    "bg_card": "#161b22",
    "bg_lighter": "#21262d",
    "border": "#30363d",
    "text_primary": "#c9d1d9",
    "text_secondary": "#8b949e",
    "text_dim": "#6e7681",
    "accent_red": "#ff6b6b",
    "accent_red_dark": "#c53b3b",
    "accent_white": "#ffffff",
    "accent_green": "#3fb950",
    "accent_green_dim": "#238636",
    "accent_cyan": "#58a6ff",
    "accent_purple": "#a371f7",
    "accent_orange": "#d29922",
}

OUT_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets")
PROFILE_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "profile")

# Ensure directories exist
os.makedirs(OUT_DIR, exist_ok=True)
os.makedirs(PROFILE_DIR, exist_ok=True)


def xe(s):
    """HTML escape"""
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


# ==============================================================================
# HERO BANNER SVG
# ==============================================================================
def build_hero():
    """Animated hero banner with particle effects and neural network patterns"""
    W, H = 1000, 320
    lines = []

    lines.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
    lines.append('<defs>')

    # Background gradient
    lines.append(
        f'<linearGradient id="heroBg" x1="0%" y1="0%" x2="100%" y2="100%">'
        f'<stop offset="0%" stop-color="{COLORS["bg_dark"]}"/>'
        f'<stop offset="50%" stop-color="#0a0f14"/>'
        f'<stop offset="100%" stop-color="{COLORS["bg_dark"]}"/>'
        f'</linearGradient>'
    )

    # Glowing effect
    lines.append(
        '<filter id="glow">'
        '<feGaussianBlur stdDeviation="3" result="blur"/>'
        '<feMerge><feMergeNode in="blur"/><feMergeNode in="SourceGraphic"/></feMerge>'
        '</filter>'
    )

    # Neural network node gradient
    lines.append(
        f'<radialGradient id="nodeGrad" cx="50%" cy="50%" r="50%">'
        f'<stop offset="0%" stop-color="{COLORS["accent_green"]}"/>'
        f'<stop offset="100%" stop-color="{COLORS["accent_green_dim"]}"/>'
        f'</radialGradient>'
    )

    lines.append('</defs>')

    # Background
    lines.append(f'<rect width="{W}" height="{H}" fill="url(#heroBg)"/>')

    # Grid pattern
    lines.append('<pattern id="grid" x="0" y="0" width="50" height="50" patternUnits="userSpaceOnUse">')
    lines.append(f'<path d="M 50 0 L 0 0 0 50" fill="none" stroke="{COLORS["border"]}" stroke-width="0.5" stroke-opacity="0.3"/>')
    lines.append('</pattern>')
    lines.append(f'<rect width="{W}" height="{H}" fill="url(#grid)"/>')

    # Animated particles
    for i in range(25):
        x = random.randint(50, W - 50)
        y = random.randint(50, H - 50)
        r = random.uniform(1, 3)
        dur = random.uniform(3, 8)
        lines.append(
            f'<circle cx="{x}" cy="{y}" r="{r}" fill="{COLORS["accent_green"]}" opacity="0.3">'
            f'<animate attributeName="cy" values="{y};{y-random.randint(-20,20)};{y}" dur="{dur}s" repeatCount="indefinite"/>'
            f'<animate attributeName="opacity" values="0.1;0.4;0.1" dur="{dur}s" repeatCount="indefinite"/>'
            f'</circle>'
        )

    # Neural network nodes and connections
    nodes = [(random.randint(100, W-100), random.randint(60, H-60)) for _ in range(12)]
    for i, (x1, y1) in enumerate(nodes):
        for j, (x2, y2) in enumerate(nodes):
            if i < j and math.hypot(x2-x1, y2-y1) < 200:
                lines.append(
                    f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{COLORS["accent_cyan"]}" stroke-width="0.5" opacity="0.2">'
                    f'<animate attributeName="opacity" values="0.1;0.3;0.1" dur="{random.uniform(2,5)}s" repeatCount="indefinite"/>'
                    f'</line>'
                )

    for x, y in nodes:
        lines.append(
            f'<circle cx="{x}" cy="{y}" r="4" fill="url(#nodeGrad)" opacity="0.6">'
            f'<animate attributeName="r" values="3;5;3" dur="{random.uniform(2,4)}s" repeatCount="indefinite"/>'
            f'</circle>'
        )

    # Name
    lines.append(f'<text x="{W//2}" y="110" fill="{COLORS["accent_white"]}" font-size="42" font-weight="700" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif">{xe(DISPLAY_NAME)}</text>')

    # Role
    lines.append(f'<text x="{W//2}" y="150" fill="{COLORS["accent_red"]}" font-size="16" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif">{xe(ROLE)}</text>')

    # Animated typing text
    taglines = [
        "Building intelligent systems.",
        "Exploring machine intelligence.",
        "Engineering ideas into reality."
    ]
    for i, line in enumerate(taglines):
        y = 190 + i * 22
        lines.append(f'<text x="{W//2}" y="{y}" fill="{COLORS["text_secondary"]}" font-size="14" text-anchor="middle" font-family="ui-monospace, SFMono-Regular, monospace" opacity="0">')
        lines.append(f'<tspan>{xe(line)}</tspan>')
        lines.append(f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.1;0.8;1" begin="{i*1.5}s" dur="4.5s" repeatCount="indefinite"/>')
        lines.append('</text>')

    # Blinking cursor
    lines.append(f'<rect x="{W//2 + 160}" y="275" width="10" height="18" fill="{COLORS["accent_green"]}">')
    lines.append('<animate attributeName="opacity" values="1;0;1" dur="1s" repeatCount="indefinite"/>')
    lines.append('</rect>')

    # Decorative accent line
    lines.append(f'<line x1="{W//2 - 100}" y1="260" x2="{W//2 + 100}" y2="260" stroke="{COLORS["accent_red"]}" stroke-width="2" opacity="0.6">')
    lines.append('<animate attributeName="x1" values="350;400;350" dur="3s" repeatCount="indefinite"/>')
    lines.append('<animate attributeName="x2" values="650;600;650" dur="3s" repeatCount="indefinite"/>')
    lines.append('</line>')

    lines.append('</svg>')
    return "\n".join(lines)


# ==============================================================================
# TERMINAL CARD SVG
# ==============================================================================
def build_terminal():
    """Futuristic terminal-style card with animated typing"""
    W, H = 800, 400
    lines = []

    lines.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
    lines.append('<defs>')

    # Glass effect gradient
    lines.append(
        f'<linearGradient id="glass" x1="0%" y1="0%" x2="0%" y2="100%">'
        f'<stop offset="0%" stop-color="{COLORS["bg_lighter"]}" stop-opacity="0.95"/>'
        f'<stop offset="100%" stop-color="{COLORS["bg_card"]}" stop-opacity="0.98"/>'
        f'</linearGradient>'
    )

    # Border glow
    lines.append(
        f'<linearGradient id="borderGlow" x1="0%" y1="0%" x2="100%" y2="100%">'
        f'<stop offset="0%" stop-color="{COLORS["accent_red"]}" stop-opacity="0.5"/>'
        f'<stop offset="50%" stop-color="{COLORS["accent_cyan"]}" stop-opacity="0.3"/>'
        f'<stop offset="100%" stop-color="{COLORS["accent_green"]}" stop-opacity="0.5"/>'
        f'<animate attributeName="x1" values="0%;100%;0%" dur="4s" repeatCount="indefinite"/>'
        f'<animate attributeName="x2" values="100%;0%;100%" dur="4s" repeatCount="indefinite"/>'
        f'</linearGradient>'
    )

    lines.append('</defs>')

    # Background
    lines.append(f'<rect width="{W}" height="{H}" rx="16" fill="{COLORS["bg_dark"]}"/>')
    lines.append(f'<rect x="2" y="2" width="{W-4}" height="{H-4}" rx="14" fill="url(#glass)" stroke="url(#borderGlow)" stroke-width="2"/>')

    # Terminal header
    lines.append(f'<rect x="20" y="20" width="{W-40}" height="40" rx="8" fill="{COLORS["bg_dark"]}" opacity="0.5"/>')

    # Window controls
    lines.append('<circle cx="40" cy="40" r="6" fill="#ff5f56"/>')
    lines.append('<circle cx="60" cy="40" r="6" fill="#ffbd2e"/>')
    lines.append('<circle cx="80" cy="40" r="6" fill="#27c93f"/>')

    # Title
    lines.append(f'<text x="{W//2}" y="45" fill="{COLORS["text_dim"]}" font-size="12" text-anchor="middle" font-family="ui-monospace, monospace">{USERNAME}@developer: ~</text>')

    # Terminal content
    y_start = 90
    line_height = 30

    terminal_lines = [
        ("$ whoami", COLORS["accent_green"], DISPLAY_NAME),
        ("$ interests", COLORS["accent_cyan"], "AI/ML | Robotics | Systems | Research"),
        ("$ currently_building", COLORS["accent_cyan"], "Intelligent applications"),
        ("$ status", COLORS["accent_cyan"], "Always learning. Always building."),
    ]

    for i, (cmd, cmd_color, output) in enumerate(terminal_lines):
        y = y_start + i * line_height
        begin = i * 0.3

        # Command
        lines.append(f'<text x="40" y="{y}" fill="{cmd_color}" font-size="13" font-family="ui-monospace, monospace" opacity="0">')
        lines.append(f'<tspan>{xe(cmd)}</tspan>')
        lines.append(f'<animate attributeName="opacity" from="0" to="1" begin="{begin}s" dur="0.3s" fill="freeze"/>')
        lines.append('</text>')

        # Output
        lines.append(f'<text x="40" y="{y + 16}" fill="{COLORS["text_primary"]}" font-size="13" font-family="ui-monospace, monospace" opacity="0">')
        lines.append(f'<tspan>{xe(output)}</tspan>')
        lines.append(f'<animate attributeName="opacity" from="0" to="1" begin="{begin + 0.2}s" dur="0.3s" fill="freeze"/>')
        lines.append('</text>')

    # Blinking cursor
    cursor_y = y_start + len(terminal_lines) * line_height + 10
    lines.append(f'<text x="40" y="{cursor_y}" fill="{COLORS["accent_green"]}" font-size="13" font-family="ui-monospace, monospace">$ </text>')
    lines.append(f'<rect x="65" y="{cursor_y - 12}" width="8" height="16" fill="{COLORS["accent_green"]}">')
    lines.append('<animate attributeName="opacity" values="1;0;1" dur="1s" repeatCount="indefinite"/>')
    lines.append('</rect>')

    lines.append('</svg>')
    return "\n".join(lines)


# ==============================================================================
# ABOUT CARD SVG
# ==============================================================================
def build_about():
    """About me card with clean design"""
    W, H = 800, 280
    lines = []

    lines.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
    lines.append('<defs>')

    lines.append(
        f'<linearGradient id="aboutGrad" x1="0%" y1="0%" x2="100%" y2="100%">'
        f'<stop offset="0%" stop-color="{COLORS["bg_card"]}"/>'
        f'<stop offset="100%" stop-color="{COLORS["bg_dark"]}"/>'
        f'</linearGradient>'
    )

    lines.append('</defs>')

    lines.append(f'<rect width="{W}" height="{H}" rx="16" fill="url(#aboutGrad)" stroke="{COLORS["border"]}" stroke-width="1"/>')

    # Header accent
    lines.append(f'<rect x="0" y="0" width="{W}" height="4" rx="2" fill="{COLORS["accent_red"]}"/>')

    # Title
    lines.append(f'<text x="40" y="50" fill="{COLORS["accent_white"]}" font-size="22" font-weight="600" font-family="system-ui, sans-serif">About Me</text>')

    # Content
    about_text = "Second-year B.Tech Computer Science student exploring the intersection of AI, robotics, and software engineering. Passionate about building intelligent systems and pushing the boundaries of what's possible with technology."

    # Word wrap helper
    words = about_text.split()
    lines_per_row = 18
    rows = []
    current_row = []
    for word in words:
        current_row.append(word)
        if len(current_row) >= lines_per_row:
            rows.append(" ".join(current_row))
            current_row = []
    if current_row:
        rows.append(" ".join(current_row))

    y = 90
    for i, row in enumerate(rows):
        lines.append(f'<text x="40" y="{y}" fill="{COLORS["text_primary"]}" font-size="14" font-family="system-ui, sans-serif" opacity="0">')
        lines.append(f'<tspan>{xe(row)}</tspan>')
        lines.append(f'<animate attributeName="opacity" from="0" to="1" begin="{i*0.15}s" dur="0.4s" fill="freeze"/>')
        lines.append('</text>')
        y += 24

    # Key highlights
    highlights = [
        ("Google Student Ambassador 2026", COLORS["accent_green"]),
        ("2-time Smart India Hackathon Finalist", COLORS["accent_cyan"]),
        ("600+ LeetCode problems solved", COLORS["accent_orange"]),
    ]

    y += 20
    for i, (text, color) in enumerate(highlights):
        lines.append(f'<circle cx="50" cy="{y+5}" r="4" fill="{color}"/>')
        lines.append(f'<text x="65" y="{y+10}" fill="{COLORS["text_primary"]}" font-size="13" font-family="system-ui, sans-serif" opacity="0">')
        lines.append(f'<tspan>{xe(text)}</tspan>')
        lines.append(f'<animate attributeName="opacity" from="0" to="1" begin="{0.6 + i*0.15}s" dur="0.4s" fill="freeze"/>')
        lines.append('</text>')
        y += 28

    lines.append('</svg>')
    return "\n".join(lines)


# ==============================================================================
# SKILLS CARD SVG
# ==============================================================================
def build_skills():
    """Skills visualization with category cards"""
    W, H = 800, 380
    lines = []

    lines.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
    lines.append('<defs>')

    lines.append(
        f'<linearGradient id="skillsGrad" x1="0%" y1="0%" x2="100%" y2="100%">'
        f'<stop offset="0%" stop-color="{COLORS["bg_card"]}"/>'
        f'<stop offset="100%" stop-color="{COLORS["bg_dark"]}"/>'
        f'</linearGradient>'
    )

    lines.append('</defs>')

    lines.append(f'<rect width="{W}" height="{H}" rx="16" fill="url(#skillsGrad)" stroke="{COLORS["border"]}" stroke-width="1"/>')
    lines.append(f'<rect x="0" y="0" width="{W}" height="4" rx="2" fill="{COLORS["accent_cyan"]}"/>')

    lines.append(f'<text x="40" y="50" fill="{COLORS["accent_white"]}" font-size="22" font-weight="600" font-family="system-ui, sans-serif">Tech Stack</text>')

    # Skill categories
    categories = [
        ("Programming", ["Python", "C++", "JavaScript", "TypeScript"], COLORS["accent_green"]),
        ("AI/ML", ["PyTorch", "NumPy", "Pandas", "Scikit-learn", "Hugging Face"], COLORS["accent_cyan"]),
        ("Development", ["React", "Next.js", "FastAPI", "Node.js"], COLORS["accent_purple"]),
        ("Engineering", ["Git", "Docker", "Linux", "REST APIs"], COLORS["accent_orange"]),
    ]

    col_width = 170
    col_x = [40, 230, 420, 610]
    y_start = 90

    for col_idx, (cat_name, skills, color) in enumerate(categories):
        x = col_x[col_idx]
        y = y_start

        # Category header
        lines.append(f'<rect x="{x}" y="{y}" width="{col_width}" height="30" rx="6" fill="{color}" opacity="0.2"/>')
        lines.append(f'<text x="{x + 10}" y="{y + 20}" fill="{color}" font-size="13" font-weight="600" font-family="system-ui, sans-serif">{xe(cat_name)}</text>')

        y += 45
        for skill_idx, skill in enumerate(skills):
            lines.append(f'<rect x="{x}" y="{y}" width="4" height="14" rx="2" fill="{color}" opacity="0.6"/>')
            lines.append(f'<text x="{x + 12}" y="{y + 11}" fill="{COLORS["text_primary"]}" font-size="12" font-family="system-ui, sans-serif" opacity="0">')
            lines.append(f'<tspan>{xe(skill)}</tspan>')
            lines.append(f'<animate attributeName="opacity" from="0" to="1" begin="{(col_idx*0.2) + (skill_idx*0.1)}s" dur="0.3s" fill="freeze"/>')
            lines.append('</text>')
            y += 22

    lines.append('</svg>')
    return "\n".join(lines)


# ==============================================================================
# RESEARCH CARD SVG
# ==============================================================================
def build_research():
    """Research interests card with neural network illustration"""
    W, H = 800, 320
    lines = []

    lines.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
    lines.append('<defs>')

    lines.append(
        f'<linearGradient id="researchGrad" x1="0%" y1="0%" x2="100%" y2="100%">'
        f'<stop offset="0%" stop-color="{COLORS["bg_card"]}"/>'
        f'<stop offset="100%" stop-color="{COLORS["bg_dark"]}"/>'
        f'</linearGradient>'
    )

    # Signal animation
    lines.append(
        '<filter id="signalGlow">'
        '<feGaussianBlur stdDeviation="2" result="blur"/>'
        '<feMerge><feMergeNode in="blur"/><feMergeNode in="SourceGraphic"/></feMerge>'
        '</filter>'
    )

    lines.append('</defs>')

    lines.append(f'<rect width="{W}" height="{H}" rx="16" fill="url(#researchGrad)" stroke="{COLORS["border"]}" stroke-width="1"/>')
    lines.append(f'<rect x="0" y="0" width="{W}" height="4" rx="2" fill="{COLORS["accent_purple"]}"/>')

    lines.append(f'<text x="40" y="50" fill="{COLORS["accent_white"]}" font-size="22" font-weight="600" font-family="system-ui, sans-serif">Exploring the Frontier</text>')

    # Neural network illustration
    net_x, net_y = 500, 100
    nodes = [
        # Layer 1 (input)
        [(net_x, net_y + 30), (net_x, net_y + 90), (net_x, net_y + 150)],
        # Layer 2 (hidden)
        [(net_x + 80, net_y + 40), (net_x + 80, net_y + 90), (net_x + 80, net_y + 140)],
        # Layer 3 (output)
        [(net_x + 160, net_y + 90)],
    ]

    # Connections
    for i, layer in enumerate(nodes):
        if i < len(nodes) - 1:
            for x1, y1 in layer:
                for x2, y2 in nodes[i + 1]:
                    lines.append(
                        f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{COLORS["accent_cyan"]}" stroke-width="1" opacity="0.3">'
                        f'<animate attributeName="opacity" values="0.2;0.5;0.2" dur="{random.uniform(1,3)}s" repeatCount="indefinite"/>'
                        f'</line>'
                    )

    # Animated signals
    for i in range(3):
        signal_x = net_x
        signal_y = net_y + 60 + i * 45
        lines.append(
            f'<circle cx="{signal_x}" cy="{signal_y}" r="3" fill="{COLORS["accent_green"]}" filter="url(#signalGlow)">'
            f'<animate attributeName="cx" values="{signal_x};{signal_x + 160}" dur="2s" repeatCount="indefinite" begin="{i*0.5}s"/>'
            f'<animate attributeName="opacity" values="1;0" dur="2s" repeatCount="indefinite" begin="{i*0.5}s"/>'
            f'</circle>'
        )

    # Nodes
    for layer_idx, layer in enumerate(nodes):
        for x, y in layer:
            lines.append(
                f'<circle cx="{x}" cy="{y}" r="6" fill="{COLORS["accent_purple"]}" opacity="0.8">'
                f'<animate attributeName="r" values="5;7;5" dur="{random.uniform(1.5,2.5)}s" repeatCount="indefinite"/>'
                f'</circle>'
            )

    # Research interests
    interests = [
        "Neuromorphic Computing",
        "Brain-inspired AI",
        "Multi-Agent Systems",
        "RAG Architectures",
        "Robotics & Autonomous Systems",
        "Vision-Language-Action Models",
    ]

    y = 100
    for i, interest in enumerate(interests):
        if i < 3:
            lines.append(f'<circle cx="55" cy="{y+5}" r="3" fill="{COLORS["accent_purple"]}"/>')
            lines.append(f'<text x="70" y="{y+10}" fill="{COLORS["text_primary"]}" font-size="13" font-family="system-ui, sans-serif" opacity="0">')
            lines.append(f'<tspan>{xe(interest)}</tspan>')
            lines.append(f'<animate attributeName="opacity" from="0" to="1" begin="{i*0.15}s" dur="0.3s" fill="freeze"/>')
            lines.append('</text>')
        else:
            lines.append(f'<circle cx="55" cy="{y+35}" r="3" fill="{COLORS["accent_purple"]}"/>')
            lines.append(f'<text x="70" y="{y+40}" fill="{COLORS["text_primary"]}" font-size="13" font-family="system-ui, sans-serif" opacity="0">')
            lines.append(f'<tspan>{xe(interest)}</tspan>')
            lines.append(f'<animate attributeName="opacity" from="0" to="1" begin="{(i-3)*0.15 + 0.5}s" dur="0.3s" fill="freeze"/>')
            lines.append('</text>')
        y += 22 if i < 2 else 44

    lines.append('</svg>')
    return "\n".join(lines)


# ==============================================================================
# PROJECT CARD SVG
# ==============================================================================
def build_project_card(name, description, tech_stack, accent_color):
    """Individual project card"""
    W, H = 380, 200
    lines = []

    lines.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
    lines.append('<defs>')

    lines.append(
        f'<linearGradient id="projGrad" x1="0%" y1="0%" x2="0%" y2="100%">'
        f'<stop offset="0%" stop-color="{COLORS["bg_lighter"]}"/>'
        f'<stop offset="100%" stop-color="{COLORS["bg_card"]}"/>'
        f'</linearGradient>'
    )

    lines.append('</defs>')

    lines.append(f'<rect width="{W}" height="{H}" rx="12" fill="url(#projGrad)" stroke="{COLORS["border"]}" stroke-width="1"/>')

    # Accent bar
    lines.append(f'<rect x="0" y="0" width="4" height="{H}" rx="2" fill="{accent_color}"/>')

    # Project name
    lines.append(f'<text x="20" y="40" fill="{COLORS["accent_white"]}" font-size="16" font-weight="600" font-family="system-ui, sans-serif">{xe(name)}</text>')

    # Description
    words = description.split()
    rows = []
    current = []
    for word in words:
        current.append(word)
        if len(" ".join(current)) > 35:
            rows.append(" ".join(current[:-1]))
            current = [current[-1]]
    if current:
        rows.append(" ".join(current))

    y = 70
    for row in rows[:2]:  # Max 2 lines
        lines.append(f'<text x="20" y="{y}" fill="{COLORS["text_secondary"]}" font-size="12" font-family="system-ui, sans-serif">{xe(row)}</text>')
        y += 18

    # Tech stack
    y += 15
    tech_badges = tech_stack.split(" · ")
    for i, tech in enumerate(tech_badges[:4]):
        bx = 20 + (i % 2) * 90
        by = y + (i // 2) * 22
        lines.append(f'<rect x="{bx}" y="{by-12}" width="4" height="12" rx="2" fill="{accent_color}" opacity="0.6"/>')
        lines.append(f'<text x="{bx+10}" y="{by-2}" fill="{COLORS["text_primary"]}" font-size="11" font-family="system-ui, sans-serif">{xe(tech)}</text>')

    # Link indicator
    lines.append(f'<text x="{W-20}" y="{H-20}" fill="{COLORS["accent_cyan"]}" font-size="11" text-anchor="end" font-family="system-ui, sans-serif">View Project →</text>')

    lines.append('</svg>')
    return "\n".join(lines)


# ==============================================================================
# CONTRIBUTION GRAPH SVG
# ==============================================================================
def build_contribution():
    """Animated contribution graph"""
    W, H = 850, 160
    lines = []

    lines.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
    lines.append('<defs>')

    # Glow filter
    lines.append(
        '<filter id="contribGlow">'
        '<feGaussianBlur stdDeviation="1.5" result="blur"/>'
        '<feMerge><feMergeNode in="blur"/><feMergeNode in="SourceGraphic"/></feMerge>'
        '</filter>'
    )

    lines.append('</defs>')

    lines.append(f'<rect width="{W}" height="{H}" rx="12" fill="{COLORS["bg_dark"]}" stroke="{COLORS["border"]}" stroke-width="1"/>')

    # Title
    lines.append(f'<text x="20" y="30" fill="{COLORS["text_primary"]}" font-size="14" font-weight="600" font-family="system-ui, sans-serif">Contribution Activity</text>')

    # Contribution squares
    contrib_colors = [COLORS["bg_card"], COLORS["accent_green_dim"], COLORS["accent_green"]]
    WEEKS = 52
    DAYS = 7
    SQ = 10
    GAP = 3
    STEP = SQ + GAP
    START_X = 35
    START_Y = 50

    for week in range(WEEKS):
        for day in range(DAYS):
            level = random.choices([0, 1, 2], weights=[0.7, 0.2, 0.1])[0]
            color = contrib_colors[level]
            x = START_X + week * STEP
            y = START_Y + day * STEP

            lines.append(f'<rect x="{x}" y="{y}" width="{SQ}" height="{SQ}" rx="2" fill="{color}" opacity="0">')
            delay = (week + day * 0.5) / WEEKS * 3
            lines.append(f'<animate attributeName="opacity" from="0" to="1" begin="{delay}s" dur="0.3s" fill="freeze"/>')
            if level > 0:
                lines.append(f'<animate attributeName="fill" values="{color};{COLORS["accent_white"]};{color}" keyTimes="0;0.5;1" begin="{delay}s" dur="0.6s" fill="freeze"/>')
            lines.append('</rect>')

    # Day labels
    days = ["Mon", "", "Wed", "", "Fri", "", ""]
    for i, day in enumerate(days):
        if day:
            lines.append(f'<text x="5" y="{START_Y + i * STEP + 8}" fill="{COLORS["text_dim"]}" font-size="9" font-family="system-ui, sans-serif">{day}</text>')

    lines.append('</svg>')
    return "\n".join(lines)


# ==============================================================================
# ACHIEVEMENTS CARD SVG
# ==============================================================================
def build_achievements():
    """Achievements and competitive programming card"""
    W, H = 800, 280
    lines = []

    lines.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
    lines.append('<defs>')

    lines.append(
        f'<linearGradient id="achieveGrad" x1="0%" y1="0%" x2="100%" y2="100%">'
        f'<stop offset="0%" stop-color="{COLORS["bg_card"]}"/>'
        f'<stop offset="100%" stop-color="{COLORS["bg_dark"]}"/>'
        f'</linearGradient>'
    )

    lines.append('</defs>')

    lines.append(f'<rect width="{W}" height="{H}" rx="16" fill="url(#achieveGrad)" stroke="{COLORS["border"]}" stroke-width="1"/>')
    lines.append(f'<rect x="0" y="0" width="{W}" height="4" rx="2" fill="{COLORS["accent_orange"]}"/>')

    lines.append(f'<text x="40" y="50" fill="{COLORS["accent_white"]}" font-size="22" font-weight="600" font-family="system-ui, sans-serif">Achievements</text>')

    # Achievements list
    achievements = [
        ("600+ LeetCode problems solved", COLORS["accent_green"]),
        ("200+ GeeksforGeeks problems", COLORS["accent_cyan"]),
        ("100+ NeetCode problems", COLORS["accent_purple"]),
        ("IIT Kanpur hackathon workshop winner", COLORS["accent_orange"]),
        ("Google Student Ambassador 2026", COLORS["accent_red"]),
        ("Smart India Hackathon: 2-time finalist", COLORS["accent_green"]),
    ]

    y = 90
    for i, (text, color) in enumerate(achievements):
        # Trophy icon (simple)
        lines.append(f'<circle cx="55" cy="{y+5}" r="6" fill="{color}" opacity="0.3"/>')
        lines.append(f'<circle cx="55" cy="{y+5}" r="3" fill="{color}"/>')

        lines.append(f'<text x="75" y="{y+10}" fill="{COLORS["text_primary"]}" font-size="13" font-family="system-ui, sans-serif" opacity="0">')
        lines.append(f'<tspan>{xe(text)}</tspan>')
        lines.append(f'<animate attributeName="opacity" from="0" to="1" begin="{i*0.12}s" dur="0.3s" fill="freeze"/>')
        lines.append('</text>')
        y += 28

    # Competitive platforms
    y += 15
    platforms = [
        ("LeetCode", "vaibhavyadav_2006"),
        ("GeeksforGeeks", "vaibhavyadav_2006"),
    ]

    for i, (platform, handle) in enumerate(platforms):
        x = 40 + i * 200
        lines.append(f'<rect x="{x}" y="{y}" width="180" height="50" rx="8" fill="{COLORS["bg_lighter"]}" stroke="{COLORS["border"]}" stroke-width="1"/>')
        lines.append(f'<text x="{x+15}" y="{y+20}" fill="{COLORS["text_secondary"]}" font-size="11" font-family="system-ui, sans-serif">{platform}</text>')
        lines.append(f'<text x="{x+15}" y="{y+38}" fill="{COLORS["accent_cyan"]}" font-size="12" font-weight="600" font-family="ui-monospace, monospace">{handle}</text>')

    lines.append('</svg>')
    return "\n".join(lines)


# ==============================================================================
# SOCIAL LINKS CARD SVG
# ==============================================================================
def build_social():
    """Social links card"""
    W, H = 800, 140
    lines = []

    lines.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
    lines.append('<defs>')

    lines.append(
        f'<linearGradient id="socialGrad" x1="0%" y1="0%" x2="100%" y2="100%">'
        f'<stop offset="0%" stop-color="{COLORS["bg_card"]}"/>'
        f'<stop offset="100%" stop-color="{COLORS["bg_dark"]}"/>'
        f'</linearGradient>'
    )

    lines.append('</defs>')

    lines.append(f'<rect width="{W}" height="{H}" rx="16" fill="url(#socialGrad)" stroke="{COLORS["border"]}" stroke-width="1"/>')
    lines.append(f'<rect x="0" y="0" width="{W}" height="4" rx="2" fill="{COLORS["accent_white"]}"/>')

    lines.append(f'<text x="40" y="50" fill="{COLORS["accent_white"]}" font-size="22" font-weight="600" font-family="system-ui, sans-serif">Connect With Me</text>')

    # Social links
    links = [
        ("LinkedIn", "https://www.linkedin.com/in/vaibhav-yadav-59a716355/", COLORS["accent_cyan"]),
        ("GitHub", "https://github.com/vaibhavy06", COLORS["text_primary"]),
        ("LeetCode", "https://leetcode.com/u/vaibhavyadav_2006/", COLORS["accent_orange"]),
    ]

    y = 85
    for i, (name, url, color) in enumerate(links):
        x = 40 + i * 180
        lines.append(f'<rect x="{x}" y="{y}" width="160" height="35" rx="6" fill="{color}" opacity="0.1" stroke="{color}" stroke-width="1"/>')
        lines.append(f'<text x="{x+80}" y="{y+22}" fill="{color}" font-size="13" font-weight="500" text-anchor="middle" font-family="system-ui, sans-serif">{name}</text>')

    lines.append('</svg>')
    return "\n".join(lines)


# ==============================================================================
# FOOTER SVG
# ==============================================================================
def build_footer():
    """Animated footer"""
    W, H = 800, 80
    lines = []

    lines.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
    lines.append('<defs>')

    lines.append(
        f'<linearGradient id="footerGrad" x1="0%" y1="0%" x2="100%" y2="0%">'
        f'<stop offset="0%" stop-color="{COLORS["accent_red"]}"/>'
        f'<stop offset="50%" stop-color="{COLORS["accent_cyan"]}"/>'
        f'<stop offset="100%" stop-color="{COLORS["accent_green"]}"/>'
        f'<animate attributeName="x1" values="0%;100%;0%" dur="4s" repeatCount="indefinite"/>'
        f'<animate attributeName="x2" values="100%;0%;100%" dur="4s" repeatCount="indefinite"/>'
        f'</linearGradient>'
    )

    lines.append('</defs>')

    lines.append(f'<rect width="{W}" height="{H}" rx="12" fill="{COLORS["bg_dark"]}" stroke="url(#footerGrad)" stroke-width="2"/>')

    lines.append(f'<text x="{W//2}" y="45" fill="{COLORS["text_secondary"]}" font-size="13" text-anchor="middle" font-family="system-ui, sans-serif">')
    lines.append(f'<tspan>Built with passion by {xe(DISPLAY_NAME)}</tspan>')
    lines.append(f'<animate attributeName="opacity" values="0.6;1;0.6" dur="3s" repeatCount="indefinite"/>')
    lines.append('</text>')

    lines.append('</svg>')
    return "\n".join(lines)


# ==============================================================================
# MAIN GENERATION
# ==============================================================================
def main():
    print("Generating SVG assets...")

    # Generate main assets
    svgs = {
        "hero.svg": build_hero,
        "terminal.svg": build_terminal,
        "contribution.svg": build_contribution,
    }

    for filename, builder in svgs.items():
        path = os.path.join(OUT_DIR, filename)
        with open(path, "w", encoding="utf-8") as f:
            f.write(builder())
        print(f"  [OK] {filename}")

    # Generate profile cards
    profile_svgs = {
        "about.svg": build_about,
        "skills.svg": build_skills,
        "research.svg": build_research,
        "achievements.svg": build_achievements,
        "social.svg": build_social,
        "footer.svg": build_footer,
    }

    for filename, builder in profile_svgs.items():
        path = os.path.join(PROFILE_DIR, filename)
        with open(path, "w", encoding="utf-8") as f:
            f.write(builder())
        print(f"  [OK] profile/{filename}")

    # Generate project cards
    projects = [
        ("SentinelX", "Cybersecurity Monitoring & Real-Time Threat Detection Platform", "TypeScript · FastAPI · Docker", COLORS["accent_red"]),
        ("ParkSense", "Real-Time Smart Campus Parking Slot Tracker with live map", "TypeScript · Next.js · Recharts", COLORS["accent_cyan"]),
        ("Scalable API", "Production-ready microservices backend with FastAPI", "Python · FastAPI · Kubernetes", COLORS["accent_green"]),
        ("WebShield", "Full-stack website security scanner and risk intelligence", "Python · FastAPI · React", COLORS["accent_purple"]),
    ]

    for i, (name, desc, tech, color) in enumerate(projects):
        filename = f"project-{i+1}.svg"
        path = os.path.join(PROFILE_DIR, filename)
        with open(path, "w", encoding="utf-8") as f:
            f.write(build_project_card(name, desc, tech, color))
        print(f"  [OK] profile/{filename}")

    print("\n[SUCCESS] All SVG assets generated successfully!")


if __name__ == "__main__":
    main()
