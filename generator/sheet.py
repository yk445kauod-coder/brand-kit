import json, os, sys
sys.path.insert(0, '/tmp/brandgen')
from generate import EXCLUDED, mark_inner

projects = [p for p in json.load(open('/tmp/brandgen/projects.json')) if p['repo'] not in EXCLUDED]
cols, cell, pad, top = 6, 190, 24, 150
rows = (len(projects) + cols - 1) // cols
width = pad * 2 + cols * cell
height = top + rows * cell + pad
parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img" aria-label="brand contact sheet">',
         f'  <rect width="{width}" height="{height}" fill="#0b0f14"/>',
         f'  <text x="{pad}" y="64" font-family="ui-sans-serif, system-ui, sans-serif" font-size="40" font-weight="700" fill="#f8fafc">brand kit</text>',
         f'  <text x="{pad}" y="100" font-family="ui-monospace, Menlo, monospace" font-size="18" fill="#64748b">{len(projects)} projects · one mark system · one accent each</text>']
for index, p in enumerate(projects):
    col, row = index % cols, index // cols
    x = pad + col * cell
    y = top + row * cell
    glyph = mark_inner(p)
    parts.append(f'  <g transform="translate({x + 31} {y + 6}) scale(0.95)">')
    parts.append(f'    <rect width="128" height="128" rx="26" fill="{p["ink"]}"/>')
    parts.append('    ' + glyph.replace('\n', '\n    '))
    parts.append('  </g>')
    parts.append(f'  <text x="{x + 31}" y="{y + 158}" font-family="ui-monospace, Menlo, monospace" font-size="13" fill="#94a3b8">{p["name"]}</text>')
parts.append('</svg>')
open('/tmp/brandgen/contact-sheet.svg', 'w').write('\n'.join(parts) + '\n')
print('sheet', width, 'x', height, 'rows', rows)
