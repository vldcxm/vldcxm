#!/usr/bin/env python3
"""Generate assets/projects.svg — compact ASCII project index.

One row per project: adding a project = append to PROJECTS, rerun.
Height grows by ROW_H per project, nothing else changes.
"""
import html
from pathlib import Path

# glyph, name, one-line description, stack, status, status colour
PROJECTS = [
    ("/!\\", "FIRST WARNING",
     "disaster early-warning sim — 6 hazards, drills, rescue game",
     "HTML · JS", "LIVE", "#C8FF3D"),
    ("[ ]", "NEXT SIGNAL", "slot open — shipping soon", "—", "QUEUED", "#8A8F8C"),
    ("[ ]", "NEXT SIGNAL", "slot open — shipping soon", "—", "QUEUED", "#8A8F8C"),
]

W = 1200
HEADER_H = 96
ROW_H = 64
FOOTER_H = 44


def esc(s):
    return html.escape(s)


def main():
    h = HEADER_H + ROW_H * len(PROJECTS) + FOOTER_H
    live = sum(1 for p in PROJECTS if p[4] == "LIVE")
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {h}" role="img" '
        'aria-label="Projects — First Warning, disaster early-warning sim, live">',
        f'<rect width="{W}" height="{h}" fill="#060708"/>',
        f'<rect x="28" y="28" width="{W - 56}" height="{h - 56}" fill="none" '
        'stroke="#8A8F8C" stroke-opacity=".45" stroke-dasharray="10 8"/>',
        '<g font-family="ui-monospace,Menlo,Consolas,monospace">',
        '<text x="72" y="76" font-size="24" font-weight="700" letter-spacing="5" '
        'fill="#C8FF3D">PROJECTS</text>',
        f'<text x="1128" y="76" text-anchor="end" font-size="15" letter-spacing="2" '
        f'fill="#8A8F8C">{live:02d} LIVE · {len(PROJECTS) - live:02d} SLOTS OPEN</text>',
        '<line x1="72" y1="96" x2="1128" y2="96" stroke="#ffffff" stroke-opacity=".14"/>',
    ]
    y = HEADER_H
    for i, (glyph, name, desc, stack, status, colour) in enumerate(PROJECTS, 1):
        top = y
        name_y = top + 30
        desc_y = top + 54
        dim = status != "LIVE"
        name_fill = "#8A8F8C" if dim else "#F4F4F2"
        out += [
            f'<text x="72" y="{name_y}" font-size="17" fill="#7DD3FC">{i:02d}</text>',
            f'<text x="122" y="{name_y}" xml:space="preserve" font-size="19" '
            f'font-weight="700" fill="{colour}">{esc(glyph)}</text>',
            f'<text x="196" y="{name_y}" font-size="21" font-weight="800" '
            f'letter-spacing="1" fill="{name_fill}">{esc(name)}</text>',
            f'<text x="196" y="{desc_y}" font-size="16" fill="#A7ADA9">{esc(desc)}</text>',
            f'<text x="880" y="{name_y}" font-size="15" letter-spacing="1" '
            f'fill="#8A8F8C">{esc(stack)}</text>',
        ]
        if status == "LIVE":
            out.append(
                f'<circle cx="1032" cy="{name_y - 6}" r="5" fill="{colour}">'
                '<animate attributeName="opacity" values="1;.2;1" dur="1.6s" '
                'repeatCount="indefinite"/></circle>'
            )
        else:
            out.append(
                f'<circle cx="1032" cy="{name_y - 6}" r="5" fill="none" '
                f'stroke="{colour}" stroke-width="1.5"/>'
            )
        out.append(
            f'<text x="1048" y="{name_y}" font-size="15" font-weight="700" '
            f'letter-spacing="2" fill="{colour}">{status}</text>'
        )
        y += ROW_H
        if i < len(PROJECTS):
            out.append(
                f'<line x1="72" y1="{y}" x2="1128" y2="{y}" stroke="#ffffff" '
                'stroke-opacity=".08"/>'
            )
    out += [
        f'<line x1="72" y1="{y + 8}" x2="1128" y2="{y + 8}" stroke="#ffffff" '
        'stroke-opacity=".14"/>',
        f'<text x="72" y="{y + 34}" font-size="15" fill="#8A8F8C">'
        '<tspan fill="#C8FF3D">▸ </tspan>vldcxm.github.io/disaster-management</text>',
        f'<text x="1128" y="{y + 34}" text-anchor="end" font-size="14" '
        'letter-spacing="3" fill="#8A8F8C">VLDCXM · INDEX</text>',
        '</g></svg>',
    ]
    dest = Path(__file__).resolve().parent.parent / "assets" / "projects.svg"
    dest.write_text("\n".join(out) + "\n")
    print(f"wrote {dest} ({W}x{h}, {len(PROJECTS)} rows)")


if __name__ == "__main__":
    main()
