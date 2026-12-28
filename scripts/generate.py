"""Builds the SVG panels for the profile README. Standard library only.

  python scripts/generate.py static   header, about, skills, projects, experience, buttons
  python scripts/generate.py stats    statistics, skyline and snake (needs GITHUB_TOKEN)
"""
import json, os, random, sys, urllib.request
from html import escape as e
from pathlib import Path

LOGIN = "milanPR15"
OUT = Path(__file__).resolve().parent.parent / "assets"
BG, PANEL, LINE = "#0a0614", "#140c26", "#33235c"
CYAN, PINK, VIOLET, YELLOW = "#22f5ff", "#ff4fd8", "#a98bff", "#f9f871"
TEXT, DIM = "#f1ecff", "#b9aedb"
MONO = "'Cascadia Code',Consolas,Menlo,'DejaVu Sans Mono',monospace"
SANS = "'Segoe UI',-apple-system,Helvetica,Arial,sans-serif"


def svg(name, w, h, body, css="", label=""):
    OUT.mkdir(exist_ok=True)
    (OUT / name).write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{e(label)}">
<defs>
<linearGradient id="edge" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{CYAN}"/><stop offset=".5" stop-color="{VIOLET}"/><stop offset="1" stop-color="{PINK}"/></linearGradient>
<filter id="glow" x="-30%" y="-60%" width="160%" height="220%"><feGaussianBlur stdDeviation="4" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
</defs>
<style>text{{font-family:{SANS};fill:{TEXT}}}.m{{font-family:{MONO}}}{css}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}.motion{{display:none}}}}</style>
{body}
</svg>''', encoding="utf-8", newline="\n")


def frame(w, h, color="url(#edge)"):
    return f'<rect x="1.5" y="1.5" width="{w-3}" height="{h-3}" rx="14" fill="{BG}" stroke="{color}" stroke-width="2"/>'


def t(x, y, s, size=14, fill=TEXT, weight=400, cls="", extra=""):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" class="{cls}" style="fill:{fill}" {extra}>{e(s)}</text>'


def header():
    rnd = random.Random(15)
    w, h, hz = 880, 320, 218
    b = [f'<clipPath id="c"><rect width="{w}" height="{h}" rx="14"/></clipPath>',
         '<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#07030f"/><stop offset="1" stop-color="#3a0f5c"/></linearGradient>',
         f'<linearGradient id="sun" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{YELLOW}"/><stop offset="1" stop-color="#ff2bb0"/></linearGradient>',
         f'<clipPath id="up"><rect width="{w}" height="{hz}"/></clipPath><clipPath id="down"><rect y="{hz}" width="{w}" height="{h-hz}"/></clipPath>',
         '<g clip-path="url(#c)">', f'<rect width="{w}" height="{h}" fill="url(#sky)"/>']
    for i in range(60):
        b.append(f'<circle class="star" style="animation-delay:-{rnd.random()*4:.1f}s" cx="{rnd.randrange(w)}" cy="{rnd.randrange(hz-30)}" r="{rnd.choice([.7,1,1.4])}" fill="#fff"/>')
    b.append('<g clip-path="url(#up)"><circle cx="725" cy="176" r="96" fill="url(#sun)" opacity=".95"/>')
    for i in range(6):
        b.append(f'<rect x="620" y="{140+i*14}" width="210" height="{2+i*1.4:.1f}" fill="#2c0c49"/>')
    b.append(f'</g><g clip-path="url(#down)"><rect y="{hz}" width="{w}" height="{h-hz}" fill="#0b0418"/>')
    for i in range(-14, 15):
        b.append(f'<line x1="{440+i*34}" y1="{hz}" x2="{440+i*150}" y2="{h}" stroke="{PINK}" stroke-opacity=".5"/>')
    for i in range(7):
        b.append(f'<line class="floor" style="animation-delay:-{i*.7:.1f}s" x1="0" x2="{w}" y1="{hz}" y2="{hz}" stroke="{CYAN}" stroke-opacity=".6"/>')
    # userSpaceOnUse-free glow: a flat line has no bounding box height, so draw a thin rect
    b.append(f'</g><rect x="0" y="{hz-1}" width="{w}" height="2" fill="{CYAN}"/>')
    name = 'x="44" y="112" font-size="58" font-weight="800"'
    b.append(f'<text {name} class="g1" style="fill:{CYAN}">Milan Stojanović</text><text {name} class="g2" style="fill:{PINK}">Milan Stojanović</text><text {name}>Milan Stojanović</text>')
    b.append(t(47, 56, "NOVI SAD, SERBIA", 14, CYAN, 600, "m", 'letter-spacing="3"'))
    for i, s in enumerate(["> Full-Stack Developer", "> React, Next.js and .NET", "> Accessible interfaces, W3C standards"]):
        b.append(t(46, 158, s, 21, YELLOW, 600, f"m ty ty{i}"))
    b.append('</g>' + f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="14" fill="none" stroke="url(#edge)" stroke-width="2"/>')
    css = """.star{animation:tw 4s infinite}@keyframes tw{50%{opacity:.2}}
.floor{animation:fl 4.9s infinite cubic-bezier(.6,0,1,.6)}@keyframes fl{to{transform:translateY(104px)}}
.g1,.g2{opacity:.75}.g1{transform:translate(-3px,1px);animation:g 5s infinite}.g2{transform:translate(3px,-1px);animation:g 5s infinite reverse}
@keyframes g{0%,90%,100%{transform:translate(-2px,1px)}92%{transform:translate(-9px,-2px)}94%{transform:translate(7px,2px)}96%{transform:translate(-5px,0)}}
.ty{animation:ty 12s infinite both}.ty1{opacity:0;animation-delay:4s;animation-fill-mode:none}.ty2{opacity:0;animation-delay:8s;animation-fill-mode:none}
@keyframes ty{0%{opacity:1;clip-path:inset(-5px 100% -5px 0)}12%,31%{opacity:1;clip-path:inset(-5px 0 -5px 0)}33%,100%{opacity:0;clip-path:inset(-5px 0 -5px 0)}}"""
    svg("header.svg", w, h, "\n".join(b), css, "Milan Stojanović, full-stack developer from Novi Sad, Serbia")


SKILLS = [
    ("FRONT END", CYAN, [("Re", "React"), ("Nx", "Next.js"), ("Ts", "TypeScript"), ("Js", "JavaScript"), ("Tw", "Tailwind"), ("Ht", "HTML"), ("Cs", "CSS"), ("Wf", "Webflow")]),
    ("BACK END", PINK, [("C#", "C#"), (".N", ".NET"), ("As", "ASP.NET Core"), ("No", "Node.js"), ("Ex", "Express"), ("Py", "Python"), ("Fl", "Flask"), ("Ra", "REST APIs")]),
    ("DATA AND TOOLS", YELLOW, [("Ms", "SQL Server"), ("Pg", "PostgreSQL"), ("My", "MySQL"), ("Dk", "Docker"), ("Gt", "Git"), ("Gh", "GitHub"), ("Sc", "Scrum"), ("Ai", "AI agents")]),
]


def skills():
    w, h = 880, 424
    b = [frame(w, h)]
    for r, (title, col, items) in enumerate(SKILLS):
        y = 24 + r * 132
        b.append(t(28, y + 14, title, 14, col, 700, "m", 'letter-spacing="3"'))
        for c, (sym, name) in enumerate(items):
            x = 28 + c * 104
            b.append(f'<g><rect x="{x}" y="{y+26}" width="96" height="86" rx="9" fill="{PANEL}" stroke="{col}" stroke-opacity=".45" stroke-width="1.5"/>'
                     f'<rect class="hit" style="animation-delay:{c*.18+r*.5:.2f}s" x="{x}" y="{y+26}" width="96" height="86" rx="9" fill="{col}" fill-opacity=".14" stroke="{col}" stroke-width="2"/>'
                     + t(x + 48, y + 72, sym, 32, col, 700, "m", 'text-anchor="middle"')
                     + t(x + 48, y + 98, name, 13, TEXT, 600, "", 'text-anchor="middle"') + '</g>')
    svg("skills.svg", w, h, "\n".join(b), ".hit{opacity:0;animation:hit 6s infinite}@keyframes hit{0%,22%,100%{opacity:0}8%{opacity:1}}",
        "Skills. " + " ".join(f"{a.capitalize()}: {', '.join(n for _, n in i)}." for a, _, i in SKILLS))


PROJECTS = [
    ("hack2on", "Hack2On", "Hackathon, Apr 2026", CYAN, ["Electricity loss analytics with a grid", "map and outage tracking. Recognised for", "best technical solution."], ["Next.js", "ASP.NET Core", "SQL Server"]),
    ("security-lab", "Security Lab", "University, Oct 2026 – now", PINK, ["Interactive laboratory platform. I built", "login, sessions and CSRF protection,", "with integration tests."], ["C#", "PostgreSQL", "React"]),
    ("pulse-grid", "Pulse Grid", "University, Mar – May 2026", YELLOW, ["Esports tournaments with teams, invites,", "automatic match generation and", "bracket display."], ["TypeScript", "Express", "MySQL"]),
    ("hiking-trails", "Hiking Trails", "University, in progress", VIOLET, ["Trail sharing platform. I built ratings,", "favourites, follows and comments with", "email notifications."], ["Flask", "PostgreSQL", "React"]),
]


def projects():
    w, h = 432, 226
    for i, (slug, name, when, col, desc, tech) in enumerate(PROJECTS):
        b = [frame(w, h, col), f'<rect class="scan" style="animation-delay:{i*.8:.1f}s" x="24" y="1" width="90" height="4" rx="2" fill="{col}"/>',
             t(24, 46, name, 25, col, 800), t(24, 68, when, 13, DIM, 600, "m")]
        b += [t(24, 98 + k * 21, s, 15.5) for k, s in enumerate(desc)]
        x = 24
        for s in tech:
            cw = len(s) * 8 + 22
            b.append(f'<rect x="{x}" y="174" width="{cw}" height="28" rx="14" fill="{PANEL}" stroke="{col}" stroke-opacity=".7"/>' + t(x + cw / 2, 193, s, 13, TEXT, 600, "m", 'text-anchor="middle"'))
            x += cw + 8
        svg(f"project-{slug}.svg", w, h, "\n".join(b), ".scan{animation:sc 5s infinite alternate ease-in-out}@keyframes sc{to{transform:translateX(294px)}}", f"{name}. {' '.join(desc)} {', '.join(tech)}")


def experience():
    w, h = 880, 330
    left = [("Junior Software Engineer", "Bitcube, Feb 2026 – now", CYAN), ("Software Engineer Intern", "Bitcube, Aug 2025 – Feb 2026", VIOLET), ("Applied Software Engineering, BSc", "University of Novi Sad, 2023 – 2027 (expected)", PINK)]
    right = [("Best technical solution", "Recognition, Sotex Solutions hackathon, 2026"), ("Certified Mid-Level React Developer", "Certificates.dev, 2026"), ("Generative AI for Web Development", "Scrimba, 2026"), ("English C1", "Cambridge B2 First, Grade A")]
    b = [frame(w, h), t(28, 42, "PATH", 14, CYAN, 700, "m", 'letter-spacing="3"'), t(470, 42, "UNLOCKED", 14, YELLOW, 700, "m", 'letter-spacing="3"'),
         f'<linearGradient id="v" gradientUnits="userSpaceOnUse" x1="0" y1="82" x2="0" y2="256"><stop offset="0" stop-color="{CYAN}"/><stop offset="1" stop-color="{PINK}"/></linearGradient><line x1="38" y1="82" x2="38" y2="256" stroke="url(#v)" stroke-width="3"/>']
    for i, (a, s, c) in enumerate(left):
        y = 82 + i * 87
        b.append(f'<circle cx="38" cy="{y}" r="8" fill="{BG}" stroke="{c}" stroke-width="3" class="{"pulse" if i == 0 else ""}"/>' + t(62, y + 5, a, 18, TEXT, 700) + t(62, y + 27, s, 14.5, DIM))
    for i, (a, s) in enumerate(right):
        y = 58 + i * 64
        b.append(f'<rect x="470" y="{y}" width="382" height="56" rx="9" fill="{PANEL}" stroke="{YELLOW}" stroke-opacity=".4"/><path d="M492 {y+17}l9 11l-9 11l-9-11z" fill="{YELLOW}"/>' + t(514, y + 24, a, 16, TEXT, 700) + t(514, y + 44, s, 13.5, DIM))
    svg("experience.svg", w, h, "\n".join(b), ".pulse{animation:p 2s infinite}@keyframes p{50%{stroke-width:7}}", "Experience, education and certificates")


def buttons():
    for slug, s, c in (("linkedin", "LinkedIn", CYAN), ("email", "Email", PINK)):
        svg(f"btn-{slug}.svg", 170, 46, f'<rect x="2" y="2" width="166" height="42" rx="21" fill="{BG}" stroke="{c}" stroke-width="2"/>' + t(85, 29, s, 17, c, 700, "m", 'text-anchor="middle"'), "", s)


QUERY = """query($l:String!){user(login:$l){
 contributionsCollection{totalCommitContributions totalPullRequestContributions
  contributionCalendar{totalContributions weeks{contributionDays{date weekday contributionCount contributionLevel}}}}
 repositories(first:100,ownerAffiliations:OWNER,isFork:false,privacy:PUBLIC){nodes{name languages(first:20){edges{size node{name}}}}}}}"""


def fetch():
    req = urllib.request.Request("https://api.github.com/graphql", json.dumps({"query": QUERY, "variables": {"l": LOGIN}}).encode(),
                                 {"Authorization": "Bearer " + os.environ["GITHUB_TOKEN"], "Content-Type": "application/json"})
    data = json.load(urllib.request.urlopen(req, timeout=30))
    if data.get("errors"):
        raise SystemExit(data["errors"])
    return data["data"]["user"]


def stats(u):
    cc = u["contributionsCollection"]
    days = [d for wk in cc["contributionCalendar"]["weeks"] for d in wk["contributionDays"]]
    lang = {}
    for r in u["repositories"]["nodes"]:
        if r["name"] == LOGIN:  # this profile repo is not a project
            continue
        for x in r["languages"]["edges"]:
            lang[x["node"]["name"]] = lang.get(x["node"]["name"], 0) + x["size"]
    total = sum(lang.values()) or 1
    top = sorted(lang.items(), key=lambda x: -x[1])[:4]
    w, h = 880, 236
    b = [frame(w, h), t(28, 40, "LAST 12 MONTHS", 14, CYAN, 700, "m", 'letter-spacing="3"')]
    cells = [(cc["contributionCalendar"]["totalContributions"], "contributions", CYAN), (cc["totalCommitContributions"], "commits", PINK),
             (cc["totalPullRequestContributions"], "pull requests", YELLOW), (sum(d["contributionCount"] > 0 for d in days), "active days", VIOLET)]
    for i, (n, s, c) in enumerate(cells):
        x = 28 + i * 209
        b.append(f'<rect x="{x}" y="56" width="197" height="76" rx="9" fill="{PANEL}" stroke="{c}" stroke-opacity=".5"/>' + t(x + 18, 98, f"{n:,}", 32, c, 800, "m") + t(x + 18, 120, s, 14, DIM, 600))
    b.append(t(28, 164, "LANGUAGES IN MY PUBLIC REPOSITORIES", 14, PINK, 700, "m", 'letter-spacing="2"'))
    b.append('<clipPath id="bar"><rect x="28" y="176" width="824" height="14" rx="7"/></clipPath><g clip-path="url(#bar)">' + f'<rect x="28" y="176" width="824" height="14" fill="{LINE}"/>')
    x, lx, leg = 28, 28, []
    for (name, size), c in zip(top, (CYAN, PINK, YELLOW, VIOLET)):
        bw = 824 * size / total
        b.append(f'<rect x="{x:.1f}" y="176" width="{bw:.1f}" height="14" fill="{c}"/>')
        s = f"{name} {100*size/total:.1f}%"
        leg.append(f'<circle cx="{lx+6}" cy="211" r="5" fill="{c}"/>' + t(lx + 18, 216, s, 14, TEXT, 600))
        x += bw
        lx += len(s) * 8.5 + 44
    svg("stats.svg", w, h, "\n".join(b + ["</g>"] + leg), "", "GitHub statistics for the last 12 months: " + ", ".join(f"{n} {s}" for n, s, _ in cells))


def snake(u):
    weeks = u["contributionsCollection"]["contributionCalendar"]["weeks"][-53:]
    w, h, st, ox, oy, T, pad = 880, 148, 15.5, 30, 20, 48, 8
    colors = {"NONE": "#1c1236", "FIRST_QUARTILE": "#5b2a9d", "SECOND_QUARTILE": "#a52fc0", "THIRD_QUARTILE": PINK, "FOURTH_QUARTILE": CYAN}
    span = len(weeks) * 7 + 2 * pad

    def pos(c, r):
        return ox + c * st + 6, oy + r * st + 6

    b = [frame(w, h)]
    for c, wk in enumerate(weeks):
        for d in wk["contributionDays"]:
            r = d["weekday"]
            x, y = ox + c * st, oy + r * st
            b.append(f'<rect x="{x}" y="{y}" width="12.5" height="12.5" rx="3" fill="{colors["NONE"]}"/>')
            if d["contributionCount"]:
                step = c * 7 + (r if c % 2 == 0 else 6 - r) + pad
                b.append(f'<rect class="eat" style="animation-delay:{step/span*T-T:.2f}s" x="{x}" y="{y}" width="12.5" height="12.5" rx="3" fill="{colors[d["contributionLevel"]]}"/>')
    pts = [pos(-pad, 0)] + [pos(c, r) for c in range(len(weeks)) for r in ((0, 6) if c % 2 == 0 else (6, 0))]
    pts.append((pts[-1][0] + pad * st, pts[-1][1]))
    path = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    b.append(f'<clipPath id="in"><rect x="3" y="3" width="{w-6}" height="{h-6}" rx="12"/></clipPath><g clip-path="url(#in)"><g class="motion">')
    for k in range(6, -1, -1):
        s = 14 - k * .9
        fill = YELLOW if k == 0 else "#c9f56a"
        b.append(f'<rect x="{-s/2:.1f}" y="{-s/2:.1f}" width="{s:.1f}" height="{s:.1f}" rx="4" fill="{fill}"><animateMotion dur="{T}s" begin="{k*T/span-T:.2f}s" repeatCount="indefinite" path="{path}"/></rect>')
    b.append("</g></g>")
    svg("snake.svg", w, h, "\n".join(b), f".eat{{animation:eat {T}s linear infinite}}@keyframes eat{{0%{{opacity:1}}.6%,10%{{opacity:0}}18%,100%{{opacity:1}}}}", "Contribution calendar for the last year with a snake eating the squares")


CODE = [
    ("const milan = {", ""),
    ("  role:", '"Junior Software Engineer at Bitcube",'),
    ("  studies:", '"Software Engineering, University of Novi Sad",'),
    ("  frontEnd:", '["React", "Next.js", "TypeScript"],'),
    ("  backEnd:", '[".NET Web API", "SQL"],'),
    ("  caresAbout:", '["accessibility", "clean code", "code review"],'),
    ("  building:", '"Hiking Trails, with Flask and React",'),
    ("};", ""),
]


def about():
    w, h = 880, 298
    b = [frame(w, h), f'<path d="M2.5 44h{w-5}" stroke="{LINE}" stroke-width="1.5"/>']
    b += [f'<circle cx="{28+i*22}" cy="24" r="6" fill="{c}"/>' for i, c in enumerate((PINK, YELLOW, CYAN))]
    b.append(t(w / 2, 29, "milan.ts", 14, DIM, 600, "m", 'text-anchor="middle"'))
    for i, (key, val) in enumerate(CODE):
        y = 76 + i * 28
        b.append(t(44, y, str(i + 1), 15, "#8577b3", 400, "m", 'text-anchor="end"'))
        if key.startswith("const"):
            spans = [("const ", PINK), ("milan ", CYAN), ("= {", TEXT)]
        else:
            spans = [(key + (" " if val else ""), VIOLET if val else TEXT)]
            for k, part in enumerate(val.split('"')):
                spans.append((f'"{part}"', YELLOW) if k % 2 else (part, TEXT))
        inner = "".join(f'<tspan style="fill:{c}">{e(s)}</tspan>' for s, c in spans if s)
        b.append(f'<text x="66" y="{y}" font-size="17" class="m ln" xml:space="preserve" style="animation-delay:{i*.35:.2f}s">{inner}</text>')
    b.append(f'<rect class="cur" x="92" y="{76+7*28-15}" width="10" height="19" fill="{CYAN}"/>')
    svg("about.svg", w, h, "\n".join(b), ".ln{animation:ln .5s both}@keyframes ln{from{opacity:0;transform:translateX(-14px)}}.cur{animation:cu 1.1s steps(1) infinite}@keyframes cu{50%{opacity:0}}",
        "About Milan, written as a TypeScript object")


def skyline(u):
    weeks = u["contributionsCollection"]["contributionCalendar"]["weeks"][-53:]
    days = [d for wk in weeks for d in wk["contributionDays"]]
    sums = [sum(d["contributionCount"] for d in wk["contributionDays"]) for wk in weeks]
    peak = max(sums) or 1
    streak = best = 0
    for d in days:
        streak = streak + 1 if d["contributionCount"] else 0
        best = max(best, streak)
    per_day = [sum(d["contributionCount"] for d in days if d["weekday"] == k) for k in range(7)]
    busiest = ("Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday")[per_day.index(max(per_day))]
    w, h, base, top = 880, 330, 262, 150
    rnd = random.Random(7)
    b = [frame(w, h), f'<linearGradient id="haze" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{PINK}" stop-opacity="0"/><stop offset="1" stop-color="{PINK}" stop-opacity=".28"/></linearGradient>',
         f'<rect x="2.5" y="130" width="{w-5}" height="{base-130}" fill="url(#haze)"/>',
         t(28, 40, "MY YEAR AS A CITY", 14, CYAN, 700, "m", 'letter-spacing="3"'), t(28, 62, "One building per week. Taller means more contributions.", 14, DIM)]
    for i, (value, label, c) in enumerate(((str(peak), "best week", CYAN), (f"{best} days", "longest streak", YELLOW), (busiest, "busiest day", PINK))):
        x = 852 - (2 - i) * 142
        b.append(t(x, 44, value, 21, c, 800, "m", 'text-anchor="end"') + t(x, 63, label, 13, DIM, 600, "", 'text-anchor="end"'))
    step = 824 / len(weeks)
    for i, n in enumerate(sums):
        x, bw = 28 + i * step, step - 3
        if not n:
            b.append(f'<rect x="{x:.1f}" y="{base-3}" width="{bw:.1f}" height="3" fill="{LINE}"/>')
            continue
        bh = max(6, top * n / peak)
        c = (CYAN, PINK, VIOLET)[i % 3]
        g = [f'<rect x="{x:.1f}" y="{base-bh:.1f}" width="{bw:.1f}" height="{bh:.1f}" fill="{PANEL}" stroke="{c}" stroke-width="1.5"/>']
        for r in range(int((bh - 8) // 9)):
            for k in range(2):
                if rnd.random() < .6:
                    blink = f' class="win" style="animation-delay:-{rnd.random()*6:.1f}s"' if rnd.random() < .3 else ""
                    g.append(f'<rect{blink} x="{x+2.6+k*4.7:.1f}" y="{base-bh+6+r*9:.1f}" width="3" height="4.5" fill="{YELLOW}"/>')
        b.append(f'<g class="up" style="animation-delay:{i*.03:.2f}s">{"".join(g)}</g>')
    b.append(f'<rect x="2.5" y="{base}" width="{w-5}" height="2" fill="{CYAN}"/>')
    for i in range(-14, 15):
        x1, x2 = 440 + i * 31, 440 + i * 60
        if 4 < x2 < w - 4:
            b.append(f'<line x1="{x1}" y1="{base+2}" x2="{x2}" y2="{h-32}" stroke="{PINK}" stroke-opacity=".4"/>')
    seen = None
    for i, wk in enumerate(weeks):
        m = wk["contributionDays"][0]["date"][5:7]
        if m != seen and i < len(weeks) - 2 and (seen is not None or i == 0):
            if i == 0 or i > 2:
                b.append(t(round(28 + i * step, 1), h - 14, "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()[int(m) - 1], 13, DIM, 600))
        seen = m
    svg("skyline.svg", w, h, "\n".join(b), f".up{{transform-origin:0 {base}px;animation:up .9s both cubic-bezier(.2,.9,.3,1.1)}}@keyframes up{{from{{transform:scaleY(0)}}}}.win{{animation:wi 6s steps(1) infinite}}@keyframes wi{{50%{{opacity:.15}}}}",
        f"Contributions per week over the last year drawn as a city. Best week {peak}, longest streak {best} days, busiest day {busiest}")


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    if mode == "static":
        header(); about(); skills(); projects(); experience(); buttons()
    elif mode == "stats":
        user = fetch(); stats(user); skyline(user); snake(user)
    else:
        raise SystemExit(__doc__)
