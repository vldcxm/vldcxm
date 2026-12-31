#!/usr/bin/env python3
"""Generate assets/projects.svg — compact one-line-per-project index strip.

Adding a project = append to PROJECTS and rerun; height grows by ROW_H only.
No placeholder slots: the strip is only as tall as the real projects.
"""
import html
from pathlib import Path

# glyph, name, short description, stack, status, status colour
PROJECTS = [
    ("/!\\", "FIRST WARNING",
     "early-warning sim — 6 hazards, drills, rescue",
     "HTML · JS", "LIVE", "#C8FF3D"),
    (">>", "SNAG",
     "share-first media downloader — 8 platforms",
     "PYTHON · JS", "LIVE", "#C8FF3D"),
]

W = 1200
HEADER_H = 84
ROW_H = 56
FOOTER_H = 40


def esc(s):
    return html.escape(s)


def main():
    h = HEADER_H + ROW_H * len(PROJECTS) + FOOTER_H
    live = sum(1 for p in PROJECTS if p[4] == "LIVE")
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {h}" role="img" '
        'aria-label="Projects — First Warning and SNAG, both live">',
        f'<rect width="{W}" height="{h}" fill="#060708"/>',
        f'<rect x="20" y="20" width="{W - 40}" height="{h - 40}" fill="none" '
        'stroke="#8A8F8C" stroke-opacity=".45" stroke-dasharray="10 8"/>',
        '<g font-family="ui-monospace,Menlo,Consolas,monospace">',
        '<text x="56" y="62" font-size="21" font-weight="700" letter-spacing="5" '
        'fill="#C8FF3D">PROJECTS</text>',
        f'<text x="1144" y="62" text-anchor="end" font-size="14" letter-spacing="2" '
        f'fill="#8A8F8C">{live:02d} LIVE</text>',
        '<line x1="56" y1="80" x2="1144" y2="80" stroke="#ffffff" stroke-opacity=".14"/>',
    ]
    y = HEADER_H
    for i, (glyph, name, desc, stack, status, colour) in enumerate(PROJECTS, 1):
        base = y + 36  # single-line row baseline
        out += [
            f'<text x="56" y="{base}" font-size="16" fill="#7DD3FC">{i:02d}</text>',
            f'<text x="102" y="{base}" xml:space="preserve" font-size="18" '
            f'font-weight="700" fill="{colour}">{esc(glyph)}</text>',
            f'<text x="172" y="{base}" font-size="20" font-weight="800" '
            f'letter-spacing="1" fill="#F4F4F2">{esc(name)}</text>',
            f'<text x="392" y="{base}" font-size="16" fill="#A7ADA9">{esc(desc)}</text>',
            f'<text x="884" y="{base}" font-size="14" letter-spacing="1" '
            f'fill="#8A8F8C">{esc(stack)}</text>',
            f'<circle cx="1040" cy="{base - 6}" r="5" fill="{colour}">'
            '<animate attributeName="opacity" values="1;.2;1" dur="1.6s" '
            'repeatCount="indefinite"/></circle>',
            f'<text x="1056" y="{base}" font-size="15" font-weight="700" '
            f'letter-spacing="2" fill="{colour}">{status}</text>',
        ]
        y += ROW_H
        if i < len(PROJECTS):
            out.append(
                f'<line x1="56" y1="{y}" x2="1144" y2="{y}" stroke="#ffffff" '
                'stroke-opacity=".08"/>'
            )
    out += [
        f'<line x1="56" y1="{y + 4}" x2="1144" y2="{y + 4}" stroke="#ffffff" '
        'stroke-opacity=".14"/>',
        f'<text x="56" y="{y + 30}" font-size="14" fill="#8A8F8C">'
        '<tspan fill="#C8FF3D">▸ </tspan>vldcxm.github.io/disaster-management'
        ' · snag-downloader.vercel.app</text>',
        f'<text x="1144" y="{y + 30}" text-anchor="end" font-size="13" '
        'letter-spacing="3" fill="#8A8F8C">VLDCXM · INDEX</text>',
        '</g></svg>',
    ]
    dest = Path(__file__).resolve().parent.parent / "assets" / "projects.svg"
    dest.write_text("\n".join(out) + "\n")
    print(f"wrote {dest} ({W}x{h}, {len(PROJECTS)} project rows)")


if __name__ == "__main__":
    main()
