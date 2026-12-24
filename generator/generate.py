#!/usr/bin/env python3
"""Generates a logo mark, a social banner and an animated preview per project.

One system: 128px mark on a rounded ink tile, 1280x640 banner, 640x360
preview. Projects differ by accent, glyph and words - not by layout, which is
what makes a set of repositories read as one studio rather than 40 logos.
"""
import json, os, sys
from glyphs import GLYPHS
from marks import BESPOKE, IDEA, INITIALS

# These projects keep their own logo; the kit was reverted in their repos.
EXCLUDED = {'gasbase', 'webside', 'tracebook', 'names-network-manager', 'smart-board.io',
            'htmly', 'lava-research-assistant', 'wowdgits', 'egytronic-platform', 'overload-js', 'smartboard-production-ready'}

OUT = sys.argv[1] if len(sys.argv) > 1 else 'out'
DATA = sys.argv[2] if len(sys.argv) > 2 else 'projects.json'

SANS = "ui-sans-serif, system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"

def esc(text):
    return (str(text).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;'))

LETTERMARK = '''<text x="64" y="80" text-anchor="middle" font-family="{sans}" font-size="52" font-weight="800" letter-spacing="-2" fill="{accent}">{initials}</text>
    <rect x="34" y="92" width="60" height="5" rx="2.5" fill="{accent}" opacity="0.55"/>'''


def mark_inner(p):
    """Bespoke construction if the project has one, otherwise a lettermark."""
    repo = p['repo']
    if repo in BESPOKE:
        return BESPOKE[repo](p['accent'], p['accent2'])
    initials = INITIALS.get(repo) or p['name'][:2].upper()
    return LETTERMARK.format(sans=SANS, accent=p['accent'], initials=initials)


def mark_svg(p):
    glyph = mark_inner(p)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128" width="128" height="128" role="img" aria-label="{esc(p['name'])}">
  <rect width="128" height="128" rx="26" fill="{p['ink']}"/>
  {glyph}
</svg>
'''

def banner_svg(p):
    glyph = mark_inner(p)
    chips = [c if c != 'NOASSERTION' else 'see LICENSE' for c in p['chips']]
    # Keep the wordmark inside 820 px whatever the name length.
    size = min(92, int(800 / max(1, len(p['name'])) / 0.72))
    chip_svg = ''
    x = 364
    for chip in chips:
        w = 22 + len(chip) * 10.5
        chip_svg += f'''  <rect x="{x}" y="470" width="{w}" height="38" rx="19" fill="none" stroke="{p['accent']}" stroke-opacity="0.45"/>
  <text x="{x + 16}" y="495" font-family="{MONO}" font-size="17" fill="{p['accent']}">{esc(chip)}</text>
'''
        x += w + 14
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 640" width="1280" height="640" role="img" aria-label="{esc(p['name'])} - {esc(p['tagline'])}">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{p['ink']}"/>
      <stop offset="1" stop-color="{p['surface']}"/>
    </linearGradient>
  </defs>
  <rect width="1280" height="640" fill="url(#bg)"/>
  <g opacity="0.13" stroke="{p['accent']}" stroke-width="1">
    <path d="M0 160 H1280 M0 320 H1280 M0 480 H1280"/>
    <path d="M320 0 V640 M640 0 V640 M960 0 V640"/>
  </g>
  <g transform="translate(88 128) scale(2.5)">
    {glyph}
  </g>
  <text x="432" y="300" font-family="{SANS}" font-size="{size}" font-weight="700" letter-spacing="-2" fill="#f8fafc">{esc(p['name'])}</text>
  <text x="436" y="356" font-family="{MONO}" font-size="26" fill="{p['accent']}">{esc(p['tagline'])}</text>
  <text x="436" y="408" font-family="{SANS}" font-size="24" fill="#94a3b8">{esc(p['line1'])}</text>
  <text x="436" y="442" font-family="{SANS}" font-size="24" fill="#94a3b8">{esc(p['line2'])}</text>
{chip_svg}  <text x="88" y="588" font-family="{MONO}" font-size="18" fill="#64748b">github.com/yk445kauod-coder/{esc(p['repo'])}</text>
</svg>
'''

def demo_svg(p):
    glyph = mark_inner(p)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 360" width="640" height="360" role="img" aria-label="{esc(p['name'])} animated brand preview">
  <rect width="640" height="360" rx="20" fill="{p['ink']}"/>
  <g opacity="0.12" stroke="{p['accent']}" stroke-width="1">
    <path d="M0 120 H640 M0 240 H640"/>
  </g>
  <g transform="translate(48 112) scale(1.05)">
    <g>
      {glyph}
      <animateTransform attributeName="transform" type="translate" values="0 8; 0 0; 0 0; 0 8" dur="4s" repeatCount="indefinite" keyTimes="0;0.15;0.85;1" calcMode="spline" keySplines="0.2 0.8 0.2 1;0 0 1 1;0.2 0.8 0.2 1"/>
    </g>
  </g>
  <circle cx="112" cy="176" r="54" fill="none" stroke="{p['accent']}" stroke-opacity="0.35">
    <animate attributeName="r" values="54;70;54" dur="4s" repeatCount="indefinite"/>
    <animate attributeName="stroke-opacity" values="0.35;0;0.35" dur="4s" repeatCount="indefinite"/>
  </circle>
  <text x="208" y="160" font-family="{SANS}" font-size="42" font-weight="700" fill="#f8fafc">{esc(p['name'])}</text>
  <text x="210" y="196" font-family="{MONO}" font-size="15" fill="{p['accent']}">{esc(p['tagline'])}</text>
  <rect x="210" y="216" width="120" height="4" rx="2" fill="{p['accent']}" opacity="0.8">
    <animate attributeName="width" values="0;220;220;0" dur="4s" repeatCount="indefinite"/>
  </rect>
  <text x="210" y="262" font-family="{SANS}" font-size="14" fill="#94a3b8">{esc(p['line1'])}</text>
  <text x="210" y="284" font-family="{SANS}" font-size="14" fill="#94a3b8">{esc(p['line2'])}</text>
  <text x="592" y="334" text-anchor="end" font-family="{MONO}" font-size="11" fill="#475569">animated brand preview</text>
</svg>
'''

def readme(p):
    if p['repo'] in BESPOKE:
        mark_note = f"Bespoke construction, drawn for this project only: {IDEA.get(p['repo'], p['idea'])}"
    else:
        mark_note = ("Lettermark `" + INITIALS.get(p['repo'], p['name'][:2].upper()) + "`. "
                     "A typographic placeholder - this project has no bespoke"
                     " construction yet, and the mark says so instead of"
                     " borrowing another project's icon.")
    return f'''# {p['name']} brand kit

Same system as the rest of the studio: one accent, a 128 px mark, a 1280x640
banner and a short animated preview. Nothing here is a redraw of the product UI;
it is the identity layer.

| File | Use |
|---|---|
| `logo-mark.svg` | 128 px mark: repository avatar, favicon source, small spaces |
| `banner.svg` | 1280x640 social card / repository social preview |
| `demo.svg` | animated preview (SMIL, no JS) for READMEs and posts |

## Tokens

| Token | Value |
|---|---|
| ink | `{p['ink']}` |
| surface | `{p['surface']}` |
| accent | `{p['accent']}` |
| accent (secondary) | `{p['accent2']}` |
| display | {SANS} |
| mono | {MONO} |

## Mark

{mark_note}

## Rules

- One accent colour per project. No shadows, bevels or glows.
- The mark stays inside a rounded 26 px tile so avatars line up in a list.
- Text never sits inside the mark; the wordmark is the banner's job.
- Facts on the banner come from the repository, not from ambition.
'''

def main():
    with open(DATA) as handle:
        projects = json.load(handle)
    for p in projects:
        if p['repo'] in EXCLUDED:
            continue
        folder = os.path.join(OUT, p['repo'])
        os.makedirs(folder, exist_ok=True)
        with open(os.path.join(folder, 'logo-mark.svg'), 'w') as handle:
            handle.write(mark_svg(p))
        with open(os.path.join(folder, 'banner.svg'), 'w') as handle:
            handle.write(banner_svg(p))
        with open(os.path.join(folder, 'demo.svg'), 'w') as handle:
            handle.write(demo_svg(p))
        with open(os.path.join(folder, 'README.md'), 'w') as handle:
            handle.write(readme(p))
        print('wrote', folder)

if __name__ == '__main__':
    main()
