#!/usr/bin/env python3
"""Generate assets/projects.svg — ASCII project card, black/acid-lime system."""
import html
from pathlib import Path

# Warning triangle, density-filled, coloured green -> yellow -> orange -> red
TRIANGLE = [
    ("          /\\          ", "#C8FF3D"),
    ("         /##\\         ", "#C8FF3D"),
    ("        /#!!#\\        ", "#A3E635"),
    ("       /##!!##\\       ", "#FACC15"),
    ("      /###!!###\\      ", "#FACC15"),
    ("     /####!!####\\     ", "#FBBF24"),
    ("    /#####!!#####\\    ", "#FB923C"),
    ("   /######!!######\\   ", "#FB923C"),
    ("  /#######..#######\\  ", "#F97316"),
    (" /##################\\ ", "#EF4444"),
    ("/____________________\\", "#EF4444"),
]
SCENE = (
    [("   ((        ))   ", "#7DD3FC", True)]
    + [(s, c, False) for s, c in TRIANGLE]
    + [
        ("   _   _      _    _   ", "#A7ADA9", False),
        ("  |_| |_|_   |_|  |_|_ ", "#8A8F8C", False),
        ("~  ~~~   ~  ~~~~  ~  ~~", "#38BDF8", False),
    ]
)
DESC = [
    "Interactive disaster management & early",
    "warning. Simulate the hazard, watch the",
    "siren level change, drill the decision.",
]
DATA = [
    ("HAZARDS", "06 · flood cyclone quake +3"),
    ("MODES", "monitor guide prepare drill"),
    ("STACK", "html · css · js — one file"),
    ("SIZE", "64 KB · zero dependencies"),
    ("SOURCES", "IMD · INCOIS · NDMA SACHET"),
]


def esc(s):
    return html.escape(s)


def main():
    out = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 560" role="img" '
        'aria-label="Projects — First Warning, interactive disaster management '
        'and early warning app, live">',
        '<rect width="1200" height="560" fill="#060708"/>',
        '<rect x="28" y="28" width="1144" height="504" fill="none" stroke="#8A8F8C" '
        'stroke-opacity=".45" stroke-dasharray="10 8"/>',
        '<g font-family="ui-monospace,Menlo,Consolas,monospace">',
        '<text x="600" y="86" text-anchor="middle" font-size="25" font-weight="700" '
        'letter-spacing="5" fill="#C8FF3D">PROJECTS</text>',
        '<line x1="72" y1="112" x2="1128" y2="112" stroke="#ffffff" stroke-opacity=".14"/>',
    ]
    # Left: ASCII scene, 15 lines x 25px from y=152 -> last baseline 502
    y = 152
    for s, c, pulse in SCENE:
        anim = ('<animate attributeName="opacity" values="1;.25;1" dur="2.4s" '
                'repeatCount="indefinite"/>') if pulse else ""
        if "!!" in s:
            pre, rest = s.split("!!", 1)
            body = f'{esc(pre)}<tspan fill="#060708">!!</tspan>{esc(rest)}'
        else:
            body = esc(s)
        out.append(
            f'<text x="150" y="{y}" xml:space="preserve" font-size="19" '
            f'font-weight="700" fill="{c}">{body}{anim}</text>'
        )
        y += 25
    out += [
        '<line x1="540" y1="132" x2="540" y2="492" stroke="#ffffff" stroke-opacity=".14"/>',
        '<text x="580" y="168" font-size="17" letter-spacing="3" fill="#7DD3FC">'
        '01 / SELECTED WORK</text>',
        '<circle cx="1046" cy="160" r="6" fill="#C8FF3D">'
        '<animate attributeName="opacity" values="1;.2;1" dur="1.6s" '
        'repeatCount="indefinite"/></circle>',
        '<text x="1062" y="168" font-size="17" font-weight="700" letter-spacing="3" '
        'fill="#C8FF3D">LIVE</text>',
        '<text x="580" y="222" font-size="44" font-weight="800" letter-spacing="2" '
        'fill="#F4F4F2">FIRST WARNING</text>',
    ]
    y = 258
    for s in DESC:
        out.append(f'<text x="580" y="{y}" font-size="19" fill="#A7ADA9">{esc(s)}</text>')
        y += 28
    y = 366
    for k, v in DATA:
        out.append(f'<text x="580" y="{y}" font-size="16" letter-spacing="2" '
                   f'fill="#8A8F8C">{k}</text>')
        out.append(f'<text x="716" y="{y}" font-size="18" fill="#F4F4F2">{esc(v)}</text>')
        y += 30
    out += [
        '<line x1="580" y1="500" x2="1128" y2="500" stroke="#ffffff" stroke-opacity=".14"/>',
        '<text x="580" y="526" font-size="17" fill="#8A8F8C">'
        '<tspan fill="#C8FF3D">▸ </tspan>vldcxm.github.io/disaster-management</text>',
        '<text x="285" y="526" text-anchor="middle" font-size="14" letter-spacing="3" '
        'fill="#8A8F8C">SIGNAL · FW-01</text>',
        '</g></svg>',
    ]
    dest = Path(__file__).resolve().parent.parent / "assets" / "projects.svg"
    dest.write_text("\n".join(out) + "\n")
    print(f"wrote {dest}")


if __name__ == "__main__":
    main()
