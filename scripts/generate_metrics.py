#!/usr/bin/env python3
"""Custom metrics card for @vldcxm — no PAT, no third-party card service.

Data: public contribution calendar + public REST API (uses GITHUB_TOKEN
from the workflow environment when present, purely for rate limits).
Renders assets/metrics.svg: isometric activity city + languages + telemetry.
"""
import json
import os
import re
import urllib.request
from collections import Counter
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

USER = "vldcxm"
NOW = datetime.now(ZoneInfo("Asia/Kolkata"))
TODAY = NOW.date()
DAYS = 182  # 26 weeks


def fetch(url, accept="application/vnd.github+json"):
    req = urllib.request.Request(url, headers={"Accept": accept, "User-Agent": f"{USER}-profile"})
    token = os.environ.get("GITHUB_TOKEN")
    if token and "api.github.com" in url:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8", "replace")


def contributions():
    """date -> count, from the public contribution calendar fragment."""
    html = fetch(f"https://github.com/users/{USER}/contributions", accept="text/html")
    counts = {}
    # tool-tips carry exact counts: "5 contributions on December 29th" / "No contributions on ..."
    cells = []
    for tag in re.findall(r"<td[^>]*ContributionCalendar-day[^>]*>", html):
        d = re.search(r'data-date="(\d{4}-\d{2}-\d{2})"', tag)
        level = re.search(r'data-level="(\d)"', tag)
        cid = re.search(r'id="([^"]+)"', tag)
        if d and level and cid:
            cells.append((d.group(1), level.group(1), cid.group(1)))
    tips = dict(re.findall(r'<tool-tip[^>]*for="([^"]+)"[^>]*>([^<]+)</tool-tip>', html))
    level_counts = {0: 0, 1: 1, 2: 3, 3: 6, 4: 10}
    for d, level, cid in cells:
        tip = tips.get(cid, "")
        m = re.match(r"(\d+) contribution", tip)
        counts[date.fromisoformat(d)] = int(m.group(1)) if m else level_counts[int(level)]
    return counts


def languages_and_repos():
    repos = json.loads(fetch(f"https://api.github.com/users/{USER}/repos?per_page=100&type=owner"))
    totals = Counter()
    for repo in repos:
        if repo.get("fork"):
            continue
        try:
            langs = json.loads(fetch(repo["languages_url"]))
        except Exception:
            continue
        totals.update(langs)
    return totals, len(repos)


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;")


def main():
    try:
        contrib = contributions()
    except Exception as e:
        print("contributions fetch failed:", e)
        contrib = {}
    try:
        langs, repo_count = languages_and_repos()
    except Exception as e:
        print("languages fetch failed:", e)
        langs, repo_count = Counter(), 0

    start = TODAY - timedelta(days=DAYS - 1)
    # align to Sunday on/before start
    start -= timedelta(days=(start.weekday() + 1) % 7)
    weeks = []
    d = start
    while d <= TODAY:
        weeks.append([contrib.get(d + timedelta(days=i), 0) for i in range(7)])
        d += timedelta(days=7)
    total = sum(contrib.get(start + timedelta(days=i), 0) for i in range((TODAY - start).days + 1))
    active = sum(1 for i in range((TODAY - start).days + 1) if contrib.get(start + timedelta(days=i), 0) > 0)
    streak, d = 0, TODAY
    if contrib.get(d, 0) == 0:
        d -= timedelta(days=1)
    while contrib.get(d, 0) > 0:
        streak += 1
        d -= timedelta(days=1)

    # --- isometric city ---
    TW, TH = 30, 15  # tile width/height
    OX, OY = 86, 128
    max_count = max([max(w) for w in weeks] + [1])
    tiles = []
    # draw back-to-front
    cells = [(wi, di, weeks[wi][di]) for wi in range(len(weeks)) for di in range(7)]
    for wi, di, count in sorted(cells, key=lambda c: c[0] + c[1]):
        cx = OX + (wi - di) * TW / 2
        cy = OY + (wi + di) * TH / 2
        h = 2 if count == 0 else 8 + 52 * (count / max_count) ** 0.6
        top = f"{cx:.0f},{cy-h:.0f} {cx+TW/2:.0f},{cy+TH/2-h:.0f} {cx:.0f},{cy+TH-h:.0f} {cx-TW/2:.0f},{cy+TH/2-h:.0f}"
        if count == 0:
            tiles.append(f'<polygon points="{top}" fill="#ffffff" fill-opacity=".045" stroke="#ffffff" stroke-opacity=".07"/>')
        else:
            left = f"{cx-TW/2:.0f},{cy+TH/2-h:.0f} {cx:.0f},{cy+TH-h:.0f} {cx:.0f},{cy+TH:.0f} {cx-TW/2:.0f},{cy+TH/2:.0f}"
            right = f"{cx+TW/2:.0f},{cy+TH/2-h:.0f} {cx:.0f},{cy+TH-h:.0f} {cx:.0f},{cy+TH:.0f} {cx+TW/2:.0f},{cy+TH/2:.0f}"
            tiles.append(f'<polygon points="{left}" fill="#3F6212"/>')
            tiles.append(f'<polygon points="{right}" fill="#65A30D"/>')
            tiles.append(f'<polygon points="{top}" fill="#C8FF3D"/>')

    # --- languages ---
    lang_rows = []
    total_bytes = sum(langs.values()) or 1
    y = 168
    for name, size in langs.most_common(5):
        pct = 100 * size / total_bytes
        lang_rows.append(
            f'<text x="742" y="{y}" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="15" fill="#EDEDED">{esc(name.lower())}</text>'
            f'<text x="1152" y="{y}" text-anchor="end" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="15" fill="#8A8F8C">{pct:.0f}%</text>'
            f'<rect x="742" y="{y+9}" width="410" height="3" fill="#ffffff" fill-opacity=".10"/>'
            f'<rect x="742" y="{y+9}" width="{410*pct/100:.0f}" height="3" fill="#C8FF3D"/>'
        )
        y += 46

    telemetry = [
        ("public repos", str(repo_count)),
        ("languages", str(len(langs))),
        ("on github since", "2021"),
        ("status", "building"),
    ]
    tele_rows = []
    y = 368
    for label, value in telemetry:
        tele_rows.append(
            f'<text x="742" y="{y}" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="14" letter-spacing="1" fill="#8A8F8C">{label}</text>'
            f'<text x="1152" y="{y}" text-anchor="end" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="15" fill="#F4F4F2">{value}</text>'
        )
        y += 30

    grid = "".join(
        f'<circle cx="{x}" cy="{yy}" r="1" fill="#ffffff" fill-opacity=".06"/>'
        for x in range(40, 1180, 44) for yy in range(36, 540, 44)
    )
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 560" role="img" aria-label="Amrit — activity, languages and telemetry">
<rect width="1200" height="560" fill="#060708"/>
{grid}
<g font-family="ui-monospace,Menlo,Consolas,monospace" font-size="13" letter-spacing="3" fill="#8A8F8C">
  <text x="48" y="58">ACTIVITY / 26 WEEKS</text>
  <text x="742" y="58">LANGUAGES</text>
  <text x="1152" y="58" text-anchor="end" fill="#C8FF3D">{NOW:%Y.%m.%d}</text>
  <text x="48" y="522">EACH TOWER = ONE DAY</text>
  <text x="742" y="342">TELEMETRY</text>
</g>
<line x1="700" y1="84" x2="700" y2="500" stroke="#ffffff" stroke-opacity=".12"/>
{''.join(tiles)}
{''.join(lang_rows)}
{''.join(tele_rows)}
</svg>
'''
    out = Path(__file__).resolve().parent.parent / "assets" / "metrics.svg"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(svg)
    print(f"wrote {out}: total={total} active={active} streak={streak} repos={repo_count} langs={dict(langs.most_common(5))}")


if __name__ == "__main__":
    main()
