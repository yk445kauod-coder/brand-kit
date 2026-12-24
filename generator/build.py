#!/usr/bin/env python3
"""Joins repository metadata with the design table and writes projects.json."""
import json, os, urllib.request
from design import DESIGN

PAT = os.environ['GH_PAT']
LABELS = {
    'cortex-mission-control': 'HELIOS',
    'orbital-space-lab': 'IGNIS',
    'names-network-manager': 'NAMES',
    'smart-board.io': 'SmartBoard',
    'egytronic-pos-cloud': 'Egytronic Cloud',
    'egytronic-pos': 'Egytronic POS',
    'overload-js': 'overload',
    'mark-framework': 'Mark',
    'alertjs': 'AlertJS',
    'awesome-readme': 'Awesome README',
    'tracebook': 'TraceBook',
    'skillstopia': 'Skillstopia',
    'flag-agent': 'Flag',
    'lava-research-assistant': 'LAVA',
    'lava-web-app': 'LAVA UI',
    'manus-cli-agent': 'Manus CLI',
    'kali-desktop-simulator': 'Kali Desktop',
    'virtual-cloud-school': 'Cloud School',
    'panda-wok': 'Panda Wok',
    'monarch-docs-engine': 'Monarch',
    'the-machine-ai-agent': 'The Machine',
    'aila-pixel-gui': 'A.I.L.A.',
    'egytronic-claw-desktop': 'Claw Desktop',
    'yousef-portfolio': 'Yousef',
    'whatsapp-daily-report': 'Daily Report',
    'nextjs-firebase-chat-starter': 'Chat Starter',
    'webside-templates': 'WebSide Kit',
    'smartboard-production-ready': 'Prod-Ready',
    'autotronic-builder': 'Autotronic',
    'automax-workflow': 'Autmax Flow',
    'yui-library': 'YUI Kit',
    'enterprise-os': 'Enterprise OS',
    'aila-pixel-gui': 'A.I.L.A.',
    'aila-pixel-gui': 'A.I.L.A.',
    'aila-pixel-gui': 'A.I.L.A.',
    'aila-pixel-gui': 'A.I.L.A.',
    'aila-pixel-gui': 'A.I.L.A.',
    'aila-pixel-gui': 'A.I.L.A.',
    'aila-pixel-gui': 'A.I.L.A.',
    'aila-pixel-gui': 'A.I.L.A.',
    'aila-pixel-gui': 'A.I.L.A.',
    'aila-pixel-gui': 'A.I.L.A.',
}

def meta(repo):
    req = urllib.request.Request('https://api.github.com/repos/yk445kauod-coder/' + repo,
                                 headers={'Authorization': 'token ' + PAT})
    data = json.load(urllib.request.urlopen(req))
    return data

def keyword(description):
    text = (description or '').lower()
    if 'arabic-first' in text or 'arabic' in text:
        return 'Arabic first'
    if 'offline-first' in text:
        return 'offline first'
    if 'client' in text:
        return 'client work'
    if 'experimental' in text or 'early-stage' in text:
        return 'experimental'
    if 'nasa' in text:
        return 'NASA Space Apps'
    if 'no build step' in text or 'no build tools' in text:
        return 'no build step'
    if 'bilingual' in text:
        return 'bilingual'
    return 'open source'

def chips_for(repo, info):
    language = info.get('language') or 'docs'
    license_name = (info.get('license') or {}).get('spdx_id') or 'no license'
    return [language, license_name, keyword(info.get('description'))]

projects = []
for repo, (accent, accent2, glyph, tagline, line1, line2, idea) in DESIGN.items():
    info = meta(repo)
    projects.append({
        'repo': repo,
        'name': LABELS.get(repo, repo.replace('-', ' ')),
        'accent': accent,
        'accent2': accent2,
        'glyph': glyph,
        'tagline': tagline,
        'line1': line1,
        'line2': line2,
        'idea': idea,
        'ink': '#0b0f14',
        'surface': '#151c26',
        'chips': chips_for(repo, info),
    })

with open('/tmp/brandgen/projects.json', 'w') as handle:
    json.dump(projects, handle, indent=2)
print('projects', len(projects))
