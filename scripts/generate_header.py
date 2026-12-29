#!/usr/bin/env python3
"""Generate Amrit's profile header. The constellation is seeded by the
date (Asia/Kolkata), so the header quietly redraws itself every day."""
import random
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

now = datetime.now(ZoneInfo("Asia/Kolkata"))
seed = now.strftime("%Y-%m-%d")
rng = random.Random(seed)
day_no = now.timetuple().tm_yday

# --- daily constellation (right-hand field) ---
pts = [(rng.uniform(760, 1140), rng.uniform(50, 330)) for _ in range(16)]
lines = []
for i, (x1, y1) in enumerate(pts):
    near = sorted(pts, key=lambda p: (p[0] - x1) ** 2 + (p[1] - y1) ** 2)[1:3]
    for x2, y2 in near:
        lines.append(
            f'<line x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" '
            f'stroke="#ffffff" stroke-opacity=".10"/>'
        )
stars = []
for i, (x, y) in enumerate(pts):
    if i == 0:  # the day's signal node
        stars.append(
            f'<circle cx="{x:.0f}" cy="{y:.0f}" r="4" fill="#C8FF3D">'
            f'<animate attributeName="r" values="3;6;3" dur="3.2s" repeatCount="indefinite"/>'
            f'<animate attributeName="opacity" values="1;.45;1" dur="3.2s" repeatCount="indefinite"/></circle>'
            f'<circle cx="{x:.0f}" cy="{y:.0f}" r="14" fill="none" stroke="#C8FF3D" stroke-opacity=".35"/>'
        )
    else:
        r = rng.choice([1.4, 1.8, 2.4])
        stars.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="#EDEDED" fill-opacity=".75"/>')

# faint dot grid
grid = "".join(
    f'<circle cx="{x}" cy="{y}" r="1" fill="#ffffff" fill-opacity=".07"/>'
    for x in range(40, 1180, 44) for y in range(36, 400, 44)
)
# ruler ticks along the bottom hairline
ticks = "".join(
    f'<line x1="{x}" y1="398" x2="{x}" y2="{390 if x % 220 == 40 else 394}" stroke="#ffffff" stroke-opacity=".25"/>'
    for x in range(40, 1180, 44)
)

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 440" role="img" aria-label="Amrit Shrivastava — computer science, software, AI">
<rect width="1200" height="440" fill="#060708"/>
{grid}
<!-- orbital system -->
<g transform="translate(950 205)">
  <g fill="none" stroke="#ffffff" stroke-opacity=".16">
    <ellipse rx="215" ry="72" transform="rotate(-18)"/>
    <ellipse rx="160" ry="52" transform="rotate(-18)"/>
    <ellipse rx="105" ry="34" transform="rotate(-18)" stroke-opacity=".28"/>
  </g>
  <circle r="3.5" fill="#C8FF3D">
    <animateMotion dur="14s" repeatCount="indefinite"
      path="M -204,66 A 215,72 -18 1,0 204,-66 A 215,72 -18 1,0 -204,66"/>
  </circle>
  <circle r="2" fill="#EDEDED">
    <animateMotion dur="8s" repeatCount="indefinite"
      path="M -100,32 A 105,34 -18 1,1 100,-32 A 105,34 -18 1,1 -100,32"/>
  </circle>
</g>
{''.join(lines)}
{''.join(stars)}
<!-- scan line -->
<rect x="0" y="0" width="1.5" height="440" fill="#C8FF3D" opacity=".28">
  <animate attributeName="x" values="-4;1204" dur="9s" repeatCount="indefinite"/>
</rect>
<!-- corner labels -->
<g font-family="ui-monospace,Menlo,Consolas,monospace" font-size="13" letter-spacing="3" fill="#8A8F8C">
  <text x="48" y="58">VLDCXM.SYS</text>
  <text x="1152" y="58" text-anchor="end">INDIA · IST</text>
  <text x="48" y="376">CS / SOFTWARE / AI</text>
  <text x="1152" y="376" text-anchor="end" fill="#C8FF3D">{now:%Y.%m.%d} · TX-{day_no:03d}</text>
</g>
<!-- name -->
<text x="44" y="215" font-family="Helvetica Neue,Helvetica,Arial,sans-serif" font-size="118" font-weight="200" letter-spacing="14" fill="#F4F4F2">AMRIT</text>
<text x="50" y="262" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="19" letter-spacing="9" fill="#B9BDBA">SHRIVASTAVA</text>
<rect x="50" y="286" width="54" height="3" fill="#C8FF3D"/>
<line x1="40" y1="398" x2="1160" y2="398" stroke="#ffffff" stroke-opacity=".18"/>
{ticks}
</svg>
'''

out = Path(__file__).resolve().parent.parent / "assets" / "header.svg"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(svg)
print(f"wrote {out} for {seed} (TX-{day_no:03d})")
