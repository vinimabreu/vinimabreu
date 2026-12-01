"""Draw the live status panel from telemetry.json: a radar of every public repo, readouts, a launch ticker.

    python3 assets/collect_telemetry.py && python3 assets/make_console.py

Same palette and type as vinimabreu.dev. Each repo is a blip on the radar: the
closer to the centre, the more recently it launched (square-root scale, so the
last weeks get room instead of piling on the centre; the rings use the same scale).
The flagships carry their names, and so does every launch of the last 30 days.
Amber is kept for project names only. Everything is drawn in place from the first frame; the only motion is
the sweep and the ticker, so a static capture never shows an empty panel. Plain SVG
with SMIL, no script and no external font, so GitHub serves it as-is.
"""

from __future__ import annotations

import json
import math
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent

W, H = 1200, 500
MONO = "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,monospace"
C = {
    "ground": "#05070A", "panel": "#0A0E14", "hair": "#1C2530", "hair2": "#26313D",
    "amber": "#FFB000", "amberdim": "#7A5600", "green": "#37D67A", "red": "#FF5C5C", "text": "#D8E1E8",
    "soft": "#A9B4BF", "muted": "#6B7683", "white": "#F2F5F8",
}
CX, CY, R = 238, 258, 160      # radar
SWEEP = 6.0                     # seconds per revolution
MONTHS = "JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC".split()


def esc(text: str) -> str:
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def stamp(iso: str) -> str:
    d = date.fromisoformat(iso)
    return f"{d.day:02d} {MONTHS[d.month - 1]} {d.year}"


def short(iso: str) -> str:
    d = date.fromisoformat(iso)
    return f"{d.day:02d} {MONTHS[d.month - 1]}"


def clip(text: str, n: int) -> str:
    return text if len(text) <= n else text[: n - 1].rstrip() + "…"


RECENT_DAYS = 30
RECENT_MAX = 6


def label_box(x: float, y: float, name: str) -> tuple[float, float, float, float]:
    """Where a blip's name lands: right of the blip on the right half, left of it on the left half."""
    w = len(name) * 10.5 * 0.6
    x0 = x + 9 if x >= CX else x - 9 - w
    return (x0 - 2, y - 6.5, x0 + w + 2, y + 7.5)


def overlaps(a: tuple, b: tuple) -> bool:
    return a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]


def radar(data: dict) -> str:
    today = date.fromisoformat(data["collected"])
    projects = data["projects"]
    oldest = max((today - date.fromisoformat(p["created"])).days for p in projects) or 1

    def radius(days: float) -> float:
        return 18 + (R - 26) * math.sqrt(min(1.0, days / oldest))
    parts = [
        f'<circle cx="{CX}" cy="{CY}" r="{R}" fill="{C["panel"]}" stroke="{C["hair2"]}"/>',
    ]
    # rings at one, three and six months
    for days, label in ((30, "1 MO"), (91, "3 MO"), (182, "6 MO")):
        r = radius(days)
        parts.append(f'<circle cx="{CX}" cy="{CY}" r="{r:.1f}" fill="none" stroke="{C["hair"]}" stroke-dasharray="2 4"/>')
        parts.append(f'<text x="{CX + r - 4:.1f}" y="{CY + 13}" text-anchor="end" font-family="{MONO}" font-size="9" fill="{C["muted"]}" letter-spacing="1">{label}</text>')
    parts.append(f'<line x1="{CX - R}" y1="{CY}" x2="{CX + R}" y2="{CY}" stroke="{C["hair"]}"/>')
    parts.append(f'<line x1="{CX}" y1="{CY - R}" x2="{CX}" y2="{CY + R}" stroke="{C["hair"]}"/>')
    # sweep: a soft wedge and an arm, rotating forever
    wedge = []
    for i in range(10):
        a0, a1 = math.radians(-90 - (i + 1) * 4), math.radians(-90 - i * 4)
        x0, y0 = CX + R * math.cos(a0), CY + R * math.sin(a0)
        x1, y1 = CX + R * math.cos(a1), CY + R * math.sin(a1)
        wedge.append(f'<path d="M{CX},{CY} L{x0:.1f},{y0:.1f} A{R},{R} 0 0 1 {x1:.1f},{y1:.1f} Z" '
                     f'fill="{C["text"]}" opacity="{0.10 * (1 - i / 10):.3f}"/>')
    parts.append(
        f'<g>{"".join(wedge)}<line x1="{CX}" y1="{CY}" x2="{CX}" y2="{CY - R}" stroke="{C["muted"]}" stroke-width="1.5"/>'
        f'<animateTransform attributeName="transform" type="rotate" from="0 {CX} {CY}" to="360 {CX} {CY}" '
        f'dur="{SWEEP:g}s" repeatCount="indefinite"/></g>'
    )
    # blips: radius by age; flagships get fixed bearings so their names never collide,
    # the rest spread by the golden angle in launch order
    golden = 137.508
    bearings = {name: 15 + 60 * k for k, name in enumerate(data["flagships"])}
    age_of = {p["name"]: (today - date.fromisoformat(p["created"])).days for p in projects}

    def spot(name: str, deg: float) -> tuple[float, float]:
        a = math.radians(deg - 90)
        r = radius(age_of[name])
        return CX + r * math.cos(a), CY + r * math.sin(a)

    # what a recent launch's name must not cover: flagship blips and names, the ring labels, the centre
    taken = [(CX - 6, CY - 6, CX + 6, CY + 6)]
    for days in (30, 91, 182):
        r = radius(days)
        taken.append((CX + r - 32, CY + 4, CX + r - 2, CY + 16))
    for name in data["flagships"]:
        if name in age_of:
            x, y = spot(name, bearings[name])
            taken += [(x - 8, y - 8, x + 8, y + 8), label_box(x, y, name)]
    # each launch of the last 30 days gets the first bearing where its blip and name fit
    recent = [p["name"] for p in projects if p["name"] not in bearings
              and age_of[p["name"]] <= RECENT_DAYS][:RECENT_MAX]
    for name in recent:
        for deg in [45, 165, 225, 345, 285, 105] + list(range(0, 360, 10)):
            x, y = spot(name, deg)
            box, dot = label_box(x, y, name), (x - 8, y - 8, x + 8, y + 8)
            if box[0] >= 22 and box[2] <= 470 and not any(overlaps(box, t) or overlaps(dot, t) for t in taken):
                break
        bearings[name] = deg
        taken += [dot, box]
    labels = []
    for i, p in enumerate(projects):
        age = (today - date.fromisoformat(p["created"])).days
        r = radius(age)
        deg = bearings.get(p["name"], (i * golden) % 360)   # 0 = up, clockwise, like the sweep
        a = math.radians(deg - 90)
        x, y = CX + r * math.cos(a), CY + r * math.sin(a)
        flagship = p["name"] in data["flagships"]
        new = p["name"] in recent
        colour = C["amber"] if flagship else C["white"] if new else C["text"]
        size = 3.6 if flagship else 3.0 if new else 2.2
        begin = SWEEP * deg / 360
        glow = (f'<animate attributeName="opacity" values="1;0.35;0.35" keyTimes="0;0.55;1" dur="{SWEEP:g}s" '
                f'begin="{begin:.2f}s" repeatCount="indefinite"/>')
        parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{size}" fill="{colour}" opacity="0.35">{glow}</circle>')
        if flagship or new:
            parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{size + 4}" fill="none" '
                         f'stroke="{C["amber"] if flagship else C["soft"]}" stroke-width="0.8" opacity="0.5"/>')
            anchor = "start" if x >= CX else "end"
            dx = 9 if x >= CX else -9
            labels.append(f'<text x="{x + dx:.1f}" y="{y + 3.5:.1f}" text-anchor="{anchor}" font-family="{MONO}" '
                          f'font-size="10.5" fill="{C["amber"]}">{esc(p["name"])}</text>')
    parts.extend(labels)
    parts.append(f'<circle cx="{CX}" cy="{CY}" r="3" fill="{C["muted"]}"/>')
    parts.append(f'<text x="{CX}" y="{CY + R + 26}" text-anchor="middle" font-family="{MONO}" font-size="10" '
                 f'fill="{C["muted"]}" letter-spacing="2">CENTRE = TODAY · {len(projects)} PUBLIC REPOS</text>')
    return "\n  ".join(parts)


def readouts(data: dict) -> str:
    x0, x1 = 480, 640
    flags = [p for p in data["projects"] if p["name"] in data["flagships"]]
    green = sum(1 for p in flags if p.get("ci") == "success")
    # the test count shown is only the flagships', each backed by a CI run anyone can open
    flag_tests = sum(p.get("tests") or 0 for p in flags)
    ci_colour = "green" if green == len(flags) and flags else "red"
    rows = [
        ("PUBLIC REPOS", [(str(data["project_count"]), "white")]),
        ("FLAGSHIP TESTS", [(f"{flag_tests:,}", "white"), (f"  in {len(flags)} repos · ", "muted"),
                            (f"CI passing {green}/{len(flags)}", ci_colour)]),
        ("LAST LAUNCH", [(data["last_launch"], "amber"), (f'  {stamp(data["last_launch_date"])}', "muted")]),
        ("WRITE-UPS", [(str(data.get("articles_published", "")), "white"), ("  published on dev.to", "muted")]),
    ]
    art = data.get("latest_article")
    if art:
        rows.append(("LAST WRITE-UP", [(clip(art["title"], 52), "text")]))
    out = []
    y = 128
    for label, segs in rows:
        spans = "".join(f'<tspan fill="{C[c]}">{esc(t)}</tspan>' for t, c in segs)
        out.append(f'<text x="{x0}" y="{y}" font-family="{MONO}" font-size="11" fill="{C["muted"]}" letter-spacing="2">{label}</text>'
                   f'<text x="{x1}" y="{y}" font-family="{MONO}" font-size="15">{spans}</text>'
                   f'<line x1="{x0}" y1="{y + 14}" x2="{W - 40}" y2="{y + 14}" stroke="{C["hair"]}"/>')
        y += 42
    return "\n  ".join(out)


def cadence(data: dict) -> str:
    """Launches per month, from each repo's creation date: one bar per month, empty months included."""
    counts: dict[str, int] = {}
    for p in data["projects"]:
        counts[p["created"][:7]] = counts.get(p["created"][:7], 0) + 1
    # every month from the first launch to the latest, so a month with none shows as 0 instead of vanishing;
    # the last nine at most, which is what fits beside the readouts
    first, last_m = min(counts), max(counts)
    y, m = int(first[:4]), int(first[5:])
    months = []
    while f"{y:04d}-{m:02d}" <= last_m:
        key = f"{y:04d}-{m:02d}"
        counts.setdefault(key, 0)
        months.append(key)
        y, m = (y + 1, 1) if m == 12 else (y, m + 1)
    months = months[-9:]
    x0, y_base, bar_w, gap, max_h = 640, 432, 34, 18, 52
    top = max(counts.values())
    parts = [f'<text x="480" y="{y_base - 18}" font-family="{MONO}" font-size="11" fill="{C["muted"]}" letter-spacing="2">LAUNCHES / MONTH</text>']
    for i, m in enumerate(months):
        h = max(3, max_h * counts[m] / top)
        x = x0 + i * (bar_w + gap)
        last = i == len(months) - 1
        parts.append(f'<rect x="{x}" y="{y_base - h:.1f}" width="{bar_w}" height="{h:.1f}" fill="{C["soft"] if last else C["hair2"]}"/>')
        parts.append(f'<text x="{x + bar_w / 2}" y="{y_base - h - 6:.1f}" text-anchor="middle" font-family="{MONO}" font-size="10" '
                     f'fill="{C["text"] if last else C["muted"]}">{counts[m]}</text>')
        parts.append(f'<text x="{x + bar_w / 2}" y="{y_base + 14}" text-anchor="middle" font-family="{MONO}" font-size="9.5" '
                     f'fill="{C["muted"]}" letter-spacing="1">{MONTHS[int(m[5:]) - 1]}</text>')
    return "\n  ".join(parts)


def ticker(data: dict) -> str:
    items = "   ·   ".join(f'{p["name"]} {short(p["created"])}' for p in data["projects"][:12])
    text = f"LAUNCH LOG   {items}   ·   "
    width = len(text) * 7.2  # 12px mono advance, approximately
    y = H - 22
    run = (f'<text y="{y}" font-family="{MONO}" font-size="12" fill="{C["muted"]}" letter-spacing="0.5">'
           f'<tspan x="0">{esc(text)}</tspan><tspan x="{width:.0f}">{esc(text)}</tspan></text>')
    return (f'<clipPath id="tk"><rect x="20" y="{y - 16}" width="{W - 40}" height="24"/></clipPath>'
            f'<line x1="20" y1="{y - 22}" x2="{W - 20}" y2="{y - 22}" stroke="{C["hair"]}"/>'
            f'<g clip-path="url(#tk)"><g>{run}<animateTransform attributeName="transform" type="translate" '
            f'from="20 0" to="{20 - width:.0f} 0" dur="{width / 40:.0f}s" repeatCount="indefinite"/></g></g>')


def build(data: dict) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img"
     aria-label="Live status: {data['project_count']} public repos on a radar by launch date, the six flagships with their tests and CI state, last launch {esc(data['last_launch'] or '')}, updated {data['collected']}">
  <defs>
    <pattern id="scan" width="4" height="3" patternUnits="userSpaceOnUse"><rect width="4" height="1" fill="#FFFFFF" opacity="0.018"/></pattern>
  </defs>
  <rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="14" fill="{C['ground']}" stroke="{C['hair2']}"/>
  <text x="32" y="44" font-family="{MONO}" font-size="12" fill="{C['text']}" letter-spacing="3" font-weight="700">LIVE STATUS</text>
  <text x="{W - 32}" y="44" text-anchor="end" font-family="{MONO}" font-size="11" fill="{C['muted']}" letter-spacing="2">FROM PUBLIC DATA · UPDATED {stamp(data['collected'])}</text>
  <line x1="20" y1="62" x2="{W - 20}" y2="62" stroke="{C['hair']}"/>
  {radar(data)}
  {readouts(data)}
  {cadence(data)}
  {ticker(data)}
  <rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="14" fill="url(#scan)"/>
</svg>
"""


def main() -> None:
    data = json.loads((HERE / "telemetry.json").read_text(encoding="utf-8"))
    out = HERE / "console.svg"
    out.write_text(build(data), encoding="utf-8")
    print(f"wrote {out.name} ({out.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
