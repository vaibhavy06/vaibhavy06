#!/usr/bin/env python3
"""
Vaibhav Yadav — GitHub profile README cards (inspired by lohithadamisetti123).

Every card is a standalone animated SVG (CSS keyframes + SMIL) so it plays
inside GitHub's <img> sandbox.

  python profile/render.py          # render all cards into profile/cards/
  STATIC=1 python profile/render.py # final frame only

With GITHUB_TOKEN set (the Action does this) it pulls real GitHub data.
"""
import base64, io, json, math, os, random, re, urllib.request, datetime as dt
from pathlib import Path

USER = "vaibhavy06"
NAME = "Vaibhav Yadav"
ROOT = Path(__file__).resolve().parent
OUT = ROOT / "cards"
OUT.mkdir(exist_ok=True)
ICONS = json.loads((ROOT / "icons.json").read_text())

# ─────────── palette: futuristic dark with red/white/electric-blue accents ───────────
BG, BG2, LINE = "#08090D", "#0D0F12", "#1A1D23"
TEXT, MUTE, DIM, INK = "#FFFFFF", "#8B949E", "#484F58", "#0A0C10"
CRIMSON, WHITE, BLUE, CYAN, GREEN = "#E63946", "#FFFFFF", "#4B8EFF", "#58A6FF", "#3FB950"
PURPLE, ORANGE, PINK = "#A371F7", "#D29922", "#FF9EB1"
HEAT = ["#0D1117", "#1E2329", "#2E4429", "#3FB950", "#4B8EFF", "#E63946"]

STATIC = os.environ.get("STATIC") == "1"


def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


BASE_CSS = """
.b{font-family:system-ui,-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif}
.m{font-family:ui-monospace,SFMono-Regular,Consolas,monospace}
.rise{animation:rise .9s cubic-bezier(.16,1,.3,1) both}@keyframes rise{from{opacity:0;transform:translateY(16px)}}
.fade{animation:fade 1s ease both}@keyframes fade{from{opacity:0}}
.pop{transform-box:fill-box;transform-origin:center;animation:pop .7s cubic-bezier(.34,1.56,.64,1) both}@keyframes pop{from{opacity:0;transform:scale(.3)}}
.blink{animation:blink 1.1s steps(1) infinite}@keyframes blink{50%{opacity:0}}
.breathe{animation:breathe 2.4s ease-in-out infinite}@keyframes breathe{50%{opacity:.35}}
.grow{transform-box:fill-box;transform-origin:left;animation:grow 1.3s cubic-bezier(.16,1,.3,1) both}@keyframes grow{from{transform:scaleX(0)}}
.shine{animation:shine 6s ease-in-out infinite}@keyframes shine{0%,55%{transform:translateX(-120%)}85%,100%{transform:translateX(220%)}}
.type{animation:type 2s steps(20) infinite}@keyframes type{0%,100%{width:0}50%{width:10px}}
.slide{animation:slide .8s ease both}@keyframes slide{from{opacity:0;transform:translateX(-20px)}}
"""
REDUCED = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"


def doc(name, w, h, body, css="", fonts=("b7", "mo")):
    style = BASE_CSS + css + REDUCED + ("*{animation:none!important}" if STATIC else "")
    if STATIC:
        body = re.sub(r"<(animate|animateTransform|animateMotion|set)\b[^>]*/>", "", body)
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
           f'viewBox="0 0 {w} {h}" fill="none"><style>{style}</style>{body}</svg>')
    (OUT / name).write_text(svg, encoding="utf-8")
    print(f"  {name:<28} {len(svg) / 1024:7.1f} KB")


def card(w, h, title=None, sub=None, rx=18, fill=BG):
    s = (f'<defs><linearGradient id="topglow" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".045"/>'
         f'<stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient></defs>'
         f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="{rx}" fill="{fill}" stroke="{LINE}"/>'
         f'<rect x="1" y="1" width="{w - 2}" height="80" rx="{rx}" fill="url(#topglow)" opacity=".5"/>')
    if title:
        s += f'<text x="32" y="48" class="b fade" font-weight="700" font-size="21" fill="{TEXT}">{esc(title)}</text>'
    if sub:
        s += f'<text x="{w - 32}" y="47" text-anchor="end" class="m fade" font-size="11.5" letter-spacing="1" fill="{DIM}">{esc(sub)}</text>'
    return s


def icon(slug, x, y, size, color=None):
    ic = ICONS.get(slug, ICONS["star"])
    col = color or "#" + ic.get("hex", "FFFFFF")
    return f'<g transform="translate({x} {y}) scale({size / 24:.4f})"><path d="{ic["d"]}" fill="{col}"/></g>'


def star(cx, cy, r, fill, n=5, inner=.45):
    pts = []
    for k in range(2 * n):
        a = math.pi * k / n - math.pi / 2
        rr = r if k % 2 == 0 else r * inner
        pts.append(f"{cx + rr * math.cos(a):.1f} {cy + rr * math.sin(a):.1f}")
    return f'<path d="M{"L".join(pts)}Z" fill="{fill}"/>'


# ─────────── data ───────────
def gql(q, v):
    tok = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if not tok:
        return None
    try:
        req = urllib.request.Request("https://api.github.com/graphql",
            data=json.dumps({"query": q, "variables": v}).encode(),
            headers={"Authorization": f"bearer {tok}", "Content-Type": "application/json", "User-Agent": "profile-render"})
        out = json.load(urllib.request.urlopen(req, timeout=30))
        if "errors" in out:
            return None
        return out["data"]
    except Exception as e:
        print(f"  GraphQL error: {e}")
        return None


def load_stats():
    q = """query($u:String!){user(login:$u){createdAt followers{totalCount}
      repositoriesContributedTo(contributionTypes:[COMMIT,PULL_REQUEST,ISSUE]){totalCount}
      pullRequests{totalCount} issues{totalCount}
      repositories(ownerAffiliations:OWNER,first:100,isFork:false,privacy:PUBLIC,orderBy:{field:PUSHED_AT,direction:DESC}){totalCount
        nodes{stargazerCount languages(first:8,orderBy:{field:SIZE,direction:DESC}){edges{size node{name color}}}}}
      contributionsCollection{totalCommitContributions restrictedContributionsCount
        contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}}}}}"""
    data = gql(q, {"u": USER})
    if data:
        u = data["user"]
        cc = u["contributionsCollection"]
        days = [(d["date"], d["contributionCount"]) for w in cc["contributionCalendar"]["weeks"] for d in w["contributionDays"]]
        langs = {}
        for n in u["repositories"]["nodes"]:
            for e in n["languages"]["edges"]:
                k = e["node"]["name"]
                langs.setdefault(k, [0, e["node"]["color"] or "#888888"])
                langs[k][0] += e["size"]
        print("  stats: live GraphQL")
        return dict(days=days, total=cc["contributionCalendar"]["totalContributions"],
                    commits=cc["totalCommitContributions"] + cc["restrictedContributionsCount"],
                    prs=u["pullRequests"]["totalCount"], issues=u["issues"]["totalCount"],
                    repos=u["repositories"]["totalCount"], stars=sum(n["stargazerCount"] for n in u["repositories"]["nodes"]),
                    followers=u["followers"]["totalCount"], contributed=u["repositoriesContributedTo"]["totalCount"],
                    years=max(1, (dt.date.today() - dt.date.fromisoformat(u["createdAt"][:10])).days // 365),
                    langs=sorted(((k, v[0], v[1]) for k, v in langs.items()), key=lambda x: -x[1]), sample=False)
    print("  stats: SAMPLE (no GITHUB_TOKEN)")
    rnd = random.Random(42)
    today = dt.date.today()
    days = []
    for k in range(370, -1, -1):
        d = today - dt.timedelta(days=k)
        p = .55 + .3 * math.sin(k / 38) + (.12 if d.weekday() < 5 else -.25)
        days.append((d.isoformat(), (rnd.randint(1, 5) + (rnd.randint(0, 16) if rnd.random() < .22 else 0)) if rnd.random() < p else 0))
    tot = sum(c for _, c in days[-365:])
    langs = [("Python", 700000, "#3572A5"), ("TypeScript", 500000, "#3178c6"), ("JavaScript", 400000, "#f1e05a"),
             ("C++", 200000, "#f34b7d"), ("HTML", 100000, "#e34c26"), ("CSS", 80000, "#563d7c")]
    return dict(days=days, total=tot, commits=int(tot * .82), prs=45, issues=18, repos=40, stars=19,
                followers=3, contributed=12, years=2, langs=langs, sample=True)


STATS = load_stats()


# ─────────── card generators ───────────

def card_01_header():
    """Animated hero header with name and rotating subtitle"""
    w, h = 900, 240
    body = card(w, h, "Vaibhav Yadav", "AI/ML Engineer | Software Developer | Research Enthusiast")
    body += f"""
<circle cx="820" cy="48" r="20" fill="{CRIMSON}" class="breathe"/>
{icon("brain", 808, 36, 24, WHITE)}
<text x="32" y="90" class="b fade" font-size="42" font-weight="800" fill="{TEXT}">Vaibhav Yadav</text>
<text x="32" y="125" class="m fade" font-size="14" fill="{CRIMSON}" style="animation-delay:.1s">vaibhavy06</text>
<text x="32" y="155" class="b fade" font-size="16" fill="{MUTE}" style="animation-delay:.2s">Building intelligent systems at the intersection of</text>
<text x="32" y="180" class="b fade" font-size="16" fill="{MUTE}" style="animation-delay:.3s">AI, research, robotics, and software engineering.</text>
"""
    doc("01-header.svg", w, h, body)


def card_02_about():
    """About me card"""
    w, h = 900, 260
    body = card(w, h, "About Me")
    lines = [
        "Second-year B.Tech Computer Science student at",
        "Maharana Pratap Engineering College, MPGI.",
        "",
        "Exploring: LLMs, Agentic AI, Neuromorphic Computing,",
        "Robotics, and Autonomous Systems."
    ]
    y = 95
    for i, line in enumerate(lines):
        if line:
            body += f'<text x="32" y="{y}" class="b fade" font-size="14" fill="{TEXT}" style="animation-delay:{i*.08}s">{esc(line)}</text>'
        y += 22

    body += f"""
<rect x="32" y="195" width="836" height="1" fill="{LINE}" opacity=".5"/>
{icon("cpu", 32, 215, 20, PURPLE)}
<text x="60" y="230" class="b fade" font-size="13" fill="{MUTE}" style="animation-delay:.5s">Neuromorphic Computing Research</text>
{icon("robot", 280, 215, 20, CYAN)}
<text x="308" y="230" class="b fade" font-size="13" fill="{MUTE}" style="animation-delay:.55s">Autonomous Robotics</text>
{icon("shield", 520, 215, 20, BLUE)}
<text x="548" y="230" class="b fade" font-size="13" fill="{MUTE}" style="animation-delay:.6s">Cybersecurity</text>
"""
    doc("02-about.svg", w, h, body)


def card_03_stack():
    """Tech stack card"""
    w, h = 900, 380
    body = card(w, h, "Tech Stack")

    categories = [
        ("Programming", ["Python", "C++", "JavaScript", "TypeScript"], CRIMSON),
        ("AI/ML", ["PyTorch", "NumPy", "Pandas", "Scikit-learn", "Hugging Face"], PURPLE),
        ("Development", ["React", "Next.js", "FastAPI", "Node.js", "Git", "Docker"], CYAN),
        ("Systems", ["Linux", "GitHub Actions", "REST APIs"], ORANGE),
    ]

    x_positions = [32, 250, 470, 690]
    y_start = 95

    for idx, (cat, skills, color) in enumerate(categories):
        x = x_positions[idx]
        y = y_start
        body += f'<rect x="{x}" y="{y-12}" width="190" height="28" rx="6" fill="{color}" opacity=".15"/>'
        body += f'<text x="{x+12}" y="{y+7}" class="b fade" font-size="12" font-weight="700" fill="{color}" style="animation-delay:{idx*.1}s">{esc(cat)}</text>'
        y += 40
        for skill in skills:
            body += f'<circle cx="{x+6}" cy="{y-4}" r="3" fill="{color}" opacity=".6"/>'
            body += f'<text x="{x+18}" y="{y}" class="b fade" font-size="12" fill="{TEXT}" style="animation-delay:{idx*.1 + skills.index(skill)*.05}s">{esc(skill)}</text>'
            y += 22

    doc("03-stack.svg", w, h, body)


def card_04_stats():
    """GitHub stats card"""
    w, h = 420, 220
    body = card(w, h, "GitHub Stats", f"{STATS['years']} years on GitHub")

    stats = [
        ("Repositories", STATS["repos"], "database"),
        ("Stars", STATS["stars"], "star"),
        ("Followers", STATS["followers"], "globe"),
        ("Commits", STATS["commits"], "lightning"),
    ]

    y = 95
    for i, (label, value, icon_name) in enumerate(stats):
        body += icon(icon_name, 32, y-12, 20, CRIMSON)
        body += f'<text x="60" y="{y}" class="b fade" font-size="24" font-weight="700" fill="{TEXT}" style="animation-delay:{i*.1}s">{value}</text>'
        body += f'<text x="60" y="{y+18}" class="b fade" font-size="11" fill="{MUTE}" style="animation-delay:{i*.1}s">{label}</text>'
        y += 45

    doc("04-stats.svg", w, h, body)


def card_04_languages():
    """Languages card"""
    w, h = 420, 220
    body = card(w, h, "Top Languages")

    langs = STATS["langs"][:5]
    total = sum(v[0] if isinstance(v[0], (int, float)) else 0 for v in langs)
    if total == 0:
        total = 1  # Avoid division by zero
    y = 95
    bar_width = 320

    for i, (lang, size, color) in enumerate(langs):
        s = size if isinstance(size, (int, float)) else 0
        pct = s / total
        bar_w = bar_width * pct
        body += f'<text x="32" y="{y}" class="b fade" font-size="13" fill="{TEXT}" style="animation-delay:{i*.1}s">{esc(lang)}</text>'
        body += f'<text x="375" y="{y}" class="m fade" font-size="12" fill="{MUTE}" style="animation-delay:{i*.1}s">{pct*100:.1f}%</text>'
        body += f'<rect x="32" y="{y+8}" width="{bar_w}" height="6" rx="3" fill="{color}" class="grow" style="animation-delay:{i*.1+.2}s"/>'
        y += 35

    doc("04-languages.svg", w, h, body)


def card_05_streak():
    """Contribution streak card"""
    w, h = 900, 160
    body = card(w, h, "Contribution Activity", f"{STATS['total']} contributions in the last year")

    # Simplified contribution visualization
    body += f'<text x="32" y="95" class="b fade" font-size="14" fill="{TEXT}">Total Contributions</text>'
    body += f'<text x="280" y="95" class="b fade" font-size="32" font-weight="700" fill="{CRIMSON}" style="animation-delay:.2s">{STATS["total"]}</text>'

    body += f'<text x="400" y="95" class="b fade" font-size="14" fill="{TEXT}" style="animation-delay:.3s">Current Streak</text>'
    body += f'<text x="580" y="95" class="b fade" font-size="32" font-weight="700" fill="{GREEN}" style="animation-delay:.4s">🔥</text>'

    body += f'<text x="32" y="130" class="m fade" font-size="11" fill="{MUTE}" style="animation-delay:.5s">Best Day: {max(d[1] for d in STATS["days"][-365:])} contributions</text>'

    doc("05-streak.svg", w, h, body)


def card_06_contributions():
    """Contribution graph animation"""
    w, h = 900, 140
    body = card(w, h, "Contribution Graph")

    # Generate contribution squares
    WEEKS = 52
    DAYS = 7
    SQ = 10
    GAP = 3
    STEP = SQ + GAP
    START_X = 32
    START_Y = 95

    # Get last 52 weeks of data
    recent_days = STATS["days"][-(WEEKS * DAYS):]

    for week in range(WEEKS):
        for day in range(DAYS):
            idx = week * DAYS + day
            if idx < len(recent_days):
                count = recent_days[idx][1]
                if count == 0:
                    color = HEAT[0]
                elif count < 3:
                    color = HEAT[1]
                elif count < 6:
                    color = HEAT[2]
                elif count < 10:
                    color = HEAT[3]
                else:
                    color = HEAT[4]
            else:
                color = HEAT[0]

            x = START_X + week * STEP
            y = START_Y + day * STEP
            delay = (week + day * 0.5) / WEEKS * 2

            body += f'<rect x="{x}" y="{y}" width="{SQ}" height="{SQ}" rx="2" fill="{color}" opacity="0" class="rise" style="animation-delay:{delay}s"/>'

    doc("06-contributions.svg", w, h, body)


def card_07_activity():
    """Activity card"""
    w, h = 900, 160
    body = card(w, h, "Recent Activity")

    activities = [
        (f"{STATS['commits']} commits", "in the last year"),
        (f"{STATS['prs']} pull requests", "opened"),
        (f"{STATS['issues']} issues", "participated in"),
    ]

    x = 32
    for i, (val, label) in enumerate(activities):
        body += f'<text x="{x}" y="95" class="b fade" font-size="28" font-weight="700" fill="{CRIMSON}" style="animation-delay:{i*.15}s">{val}</text>'
        body += f'<text x="{x}" y="118" class="b fade" font-size="12" fill="{MUTE}" style="animation-delay:{i*.15+.1}s">{label}</text>'
        x += 280

    doc("07-activity.svg", w, h, body)


def card_08_trophies():
    """Achievements card"""
    w, h = 900, 200
    body = card(w, h, "Achievements")

    achievements = [
        ("Google Student Ambassador 2026", CRIMSON),
        ("Smart India Hackathon Finalist (2x)", ORANGE),
        ("IIT Kanpur Hackathon Workshop Winner", PURPLE),
        ("600+ LeetCode Problems", GREEN),
        ("200+ GeeksforGeeks Problems", CYAN),
        ("100+ NeetCode Problems", PINK),
    ]

    y = 95
    for i, (text, color) in enumerate(achievements):
        body += icon("trophy", 32, y-12, 18, color)
        body += f'<text x="60" y="{y}" class="b fade" font-size="13" fill="{TEXT}" style="animation-delay:{i*.1}s">{esc(text)}</text>'
        y += 25

    doc("08-trophies.svg", w, h, body)


def card_09_achievements():
    """GitHub achievements visualization"""
    w, h = 900, 140
    body = card(w, h, "GitHub Achievements")

    # Simulated achievement badges
    badges = [
        ("YOLO", CRIMSON),
        ("Quickdraw", ORANGE),
        ("Arctic Code Vault", CYAN),
        ("Pull Shark", GREEN),
    ]

    x = 32
    for i, (name, color) in enumerate(badges):
        body += f'<rect x="{x}" y="85" width="160" height="40" rx="8" fill="{color}" opacity=".15" stroke="{color}" stroke-width="1"/>'
        body += f'<text x="{x+80}" y="110" class="b fade" font-size="13" font-weight="600" text-anchor="middle" fill="{color}" style="animation-delay:{i*.1}s">{name}</text>'
        x += 180

    doc("09-achievements.svg", w, h, body)


def card_10_coding():
    """Competitive programming card"""
    w, h = 900, 180
    body = card(w, h, "Competitive Programming")

    platforms = [
        ("LeetCode", "vaibhavyadav_2006", "https://leetcode.com/u/vaibhavyadav_2006/", CRIMSON),
        ("GeeksforGeeks", "vaibhavyadav_2006", "https://www.geeksforgeeks.org/user/vaibhavyadav_2006/", GREEN),
    ]

    x = 32
    for i, (platform, handle, url, color) in enumerate(platforms):
        body += f'<rect x="{x}" y="85" width="380" height="70" rx="10" fill="{BG2}" stroke="{LINE}" stroke-width="1"/>'
        body += f'<text x="{x+20}" y="110" class="b fade" font-size="14" font-weight="600" fill="{TEXT}" style="animation-delay:{i*.1}s">{platform}</text>'
        body += f'<text x="{x+20}" y="135" class="m fade" font-size="12" fill="{color}" style="animation-delay:{i*.1+.1}s">{handle}</text>'
        x += 420

    doc("10-coding.svg", w, h, body)


def card_11_repo(name, desc, tech, color, url):
    """Project card"""
    w, h = 420, 160
    body = card(w, h, None, fill=BG2)
    body += f'<rect x="1" y="1" width="{w-2}" height="6" rx="2" fill="{color}"/>'

    body += f'<text x="24" y="45" class="b fade" font-size="16" font-weight="700" fill="{TEXT}">{esc(name)}</text>'

    # Description
    words = desc.split()
    lines = []
    current = []
    for word in words:
        current.append(word)
        if len(" ".join(current)) > 35:
            lines.append(" ".join(current[:-1]))
            current = [current[-1]]
    if current:
        lines.append(" ".join(current))

    y = 70
    for line in lines[:2]:
        body += f'<text x="24" y="{y}" class="b fade" font-size="12" fill="{MUTE}" style="animation-delay:.1s">{esc(line)}</text>'
        y += 18

    # Tech stack
    techs = tech.split(" · ")
    y += 10
    for i, t in enumerate(techs[:3]):
        body += f'<rect x="24" y="{y-8}" width="3" height="10" rx="1" fill="{color}" opacity=".6"/>'
        body += f'<text x="34" y="{y}" class="b fade" font-size="11" fill="{TEXT}" style="animation-delay:{.2 + i*.05}s">{esc(t)}</text>'
        y += 18

    body += f'<text x="{w-24}" y="{h-24}" class="b fade" font-size="11" text-anchor="end" fill="{color}" style="animation-delay:.3s">View →</text>'

    filename = f"11-repo-{name.lower().replace(' ', '-').replace('/', '-')}.svg"
    doc(filename, w, h, body)


def card_12_link(name, url, color, icon_name):
    """Social link card"""
    w, h = 110, 40
    body = f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="8" fill="{BG2}" stroke="{color}" stroke-width="1"/>'
    body += icon(icon_name, 8, 8, 24, color)
    body += f'<text x="40" y="25" class="b fade" font-size="11" font-weight="600" fill="{TEXT}">{esc(name)}</text>'
    filename = f"12-link-{name.lower().replace(' ', '-')}.svg"
    doc(filename, w, h, body)


def card_12_footer():
    """Footer card"""
    w, h = 900, 60
    body = f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="30" fill="{BG}" stroke="{LINE}"/>'
    body += f'<text x="{w//2}" y="36" class="b fade" font-size="13" text-anchor="middle" fill="{MUTE}">Thanks for stopping by</text>'
    doc("12-footer.svg", w, h, body)


# ─────────── main ───────────
def main():
    print("Rendering profile cards...")
    print(f"  User: {USER}")
    print(f"  Static mode: {STATIC}")
    print()

    card_01_header()
    card_02_about()
    card_03_stack()
    card_04_stats()
    card_04_languages()
    card_05_streak()
    card_06_contributions()
    card_07_activity()
    card_08_trophies()
    card_09_achievements()
    card_10_coding()

    # Project cards
    projects = [
        ("SentinelX", "Cybersecurity Monitoring & Real-Time Threat Detection Platform", "TypeScript · FastAPI · Docker", CRIMSON, "https://github.com/vaibhavy06/sentinelx-"),
        ("ParkSense", "Real-Time Smart Campus Parking Slot Tracker with live map", "TypeScript · Next.js · Recharts", CYAN, "https://github.com/vaibhavy06/ParkSense-Real-Time-Smart-Campus-Parking-slot-Tracker"),
        ("PRALAY", "Disaster decision-support platform for Himalayan river basins", "Python · FastAPI · React", PURPLE, "https://github.com/vaibhavy06/Pralay-sih-project"),
        ("Scalable API", "Production-ready microservices backend with FastAPI", "Python · FastAPI · Kubernetes", GREEN, "https://github.com/vaibhavy06/scalable-api-system"),
    ]

    for name, desc, tech, color, url in projects:
        card_11_repo(name, desc, tech, color, url)

    # Social links
    social_links = [
        ("Email", "mailto:yadavvaibhav062006@gmail.com", CRIMSON, "email"),
        ("LinkedIn", "https://www.linkedin.com/in/vaibhav-yadav-59a716355/", "#0077B5", "linkedin"),
        ("GitHub", "https://github.com/vaibhavy06", WHITE, "github"),
        ("LeetCode", "https://leetcode.com/u/vaibhavyadav_2006/", "#FFA116", "leetcode"),
    ]

    for name, url, color, icon_name in social_links:
        card_12_link(name, url, color, icon_name)

    card_12_footer()

    print()
    print(f"Done! Cards written to {OUT}")


if __name__ == "__main__":
    main()
