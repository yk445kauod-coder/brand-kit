"""Bespoke marks: one construction per project, no shared iconography.

Each entry is SVG inner markup on a 128x128 canvas. `a` is the project accent,
`b` its secondary. These replace the earlier glyph library, which reused the
same five shapes across 47 projects - an icon set, not an identity.
"""

def gasbase(a, b):
    # A database cylinder whose front face carries a Drive triangle.
    return f'''<ellipse cx="64" cy="36" rx="34" ry="11" fill="none" stroke="{a}" stroke-width="8"/>
    <path d="M30 36 V90 A34 11 0 0 0 98 90 V36" fill="none" stroke="{a}" stroke-width="8" stroke-linecap="round"/>
    <path d="M64 58 L82 88 H46 Z" fill="{b}"/>'''

def awesome_readme(a, b):
    # A page with a folded corner, and a check that breaks out of the frame.
    return f'''<path d="M34 18 H78 L102 42 V106 H34 Z" fill="none" stroke="{a}" stroke-width="8" stroke-linejoin="round"/>
    <path d="M78 18 V42 H102" fill="none" stroke="{a}" stroke-width="8" stroke-linejoin="round"/>
    <path d="M46 62 H86" stroke="{a}" stroke-width="7" stroke-linecap="round" opacity="0.55"/>
    <path d="M46 76 H72" stroke="{a}" stroke-width="7" stroke-linecap="round" opacity="0.55"/>
    <path d="M50 94 L62 106 L108 60" fill="none" stroke="{b}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>'''

def webside(a, b):
    # Three slabs stacked upward-right: immutable versions, the top one live.
    return f'''<rect x="24" y="52" width="70" height="44" rx="9" fill="none" stroke="{a}" stroke-width="8"/>
    <rect x="31" y="41" width="70" height="44" rx="9" fill="none" stroke="{a}" stroke-width="8" opacity="0.6"/>
    <rect x="38" y="30" width="70" height="44" rx="9" fill="{b}"/>
    <circle cx="104" cy="100" r="9" fill="{a}"/>'''

def tracebook(a, b):
    # An open book whose spine is a rising streak.
    return f'''<path d="M24 42 C38 32 52 32 64 42 C76 32 90 32 104 42 V98 C90 88 76 88 64 98 C52 88 38 88 24 98 Z" fill="none" stroke="{a}" stroke-width="8" stroke-linejoin="round"/>
    <rect x="52" y="66" width="7" height="16" rx="3" fill="{b}"/>
    <rect x="62" y="56" width="7" height="26" rx="3" fill="{b}"/>
    <rect x="72" y="44" width="7" height="38" rx="3" fill="{b}"/>'''

def names(a, b):
    # A key whose bow is a network: access control, not a padlock sticker.
    return f'''<circle cx="42" cy="64" r="17" fill="none" stroke="{a}" stroke-width="8"/>
    <path d="M42 51 L56 64 M42 51 L28 64 M28 64 L56 64" stroke="{a}" stroke-width="5" opacity="0.55"/>
    <circle cx="42" cy="51" r="5" fill="{b}"/>
    <circle cx="28" cy="64" r="5" fill="{b}"/>
    <circle cx="56" cy="64" r="5" fill="{b}"/>
    <path d="M59 64 H108" stroke="{a}" stroke-width="9" stroke-linecap="round"/>
    <path d="M90 64 V82 M101 64 V76" stroke="{a}" stroke-width="8" stroke-linecap="round"/>'''

def alertjs(a, b):
    # A bell that carries an exclamation, not a stock notification glyph.
    return f'''<path d="M64 20 C46 20 40 36 40 54 V72 L30 86 H98 L88 72 V54 C88 36 82 20 64 20 Z" fill="none" stroke="{a}" stroke-width="8" stroke-linejoin="round"/>
    <path d="M53 98 C55 106 73 106 75 98" fill="none" stroke="{a}" stroke-width="8" stroke-linecap="round"/>
    <rect x="60" y="38" width="8" height="24" rx="4" fill="{b}"/>
    <circle cx="64" cy="72" r="5" fill="{b}"/>'''

def smartboard(a, b):
    # A board with one live stroke that ends in an agent cursor.
    return f'''<rect x="18" y="24" width="92" height="58" rx="8" fill="none" stroke="{a}" stroke-width="8"/>
    <path d="M64 82 V102 M40 102 H88" stroke="{a}" stroke-width="8" stroke-linecap="round"/>
    <path d="M32 70 C44 42 56 74 70 44" fill="none" stroke="{b}" stroke-width="7" stroke-linecap="round"/>
    <path d="M70 44 L84 38 L78 52 Z" fill="{b}"/>'''

def lava(a, b):
    # A flame under a lens: combustion research, not a fire emoji.
    return f'''<circle cx="56" cy="56" r="30" fill="none" stroke="{a}" stroke-width="9"/>
    <path d="M79 79 L104 104" stroke="{a}" stroke-width="11" stroke-linecap="round"/>
    <path d="M56 36 C66 50 72 56 72 66 A16 16 0 0 1 40 66 C40 58 48 54 52 46 C54 54 58 56 60 58 C62 50 58 44 56 36 Z" fill="{b}"/>'''

def egytronic_pos(a, b):
    # A barcode basket: retail, drawn as a receipt that became a cart.
    return f'''<path d="M26 42 H102 L90 78 H38 Z" fill="none" stroke="{a}" stroke-width="8" stroke-linejoin="round"/>
    <path d="M26 42 L20 24" stroke="{a}" stroke-width="8" stroke-linecap="round"/>
    <path d="M48 52 V68 M60 52 V68 M72 52 V68 M84 52 V68" stroke="{b}" stroke-width="6" stroke-linecap="round"/>
    <circle cx="48" cy="94" r="7" fill="{a}"/>
    <circle cx="82" cy="94" r="7" fill="{a}"/>'''

def skillstopia(a, b):
    # Three cards fanned into a path, the last one completed.
    return f'''<g transform="rotate(-9 57 74)"><rect x="24" y="46" width="62" height="54" rx="9" fill="none" stroke="{a}" stroke-width="8" opacity="0.45"/></g>
    <g transform="rotate(-4 62 68)"><rect x="32" y="38" width="62" height="54" rx="9" fill="none" stroke="{a}" stroke-width="8" opacity="0.7"/></g>
    <rect x="42" y="30" width="62" height="54" rx="9" fill="none" stroke="{a}" stroke-width="8"/>
    <path d="M56 56 L65 65 L82 47" fill="none" stroke="{b}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>'''

BESPOKE = {
    'gasbase': gasbase,
    'awesome-readme': awesome_readme,
    'webside': webside,
    'tracebook': tracebook,
    'names-network-manager': names,
    'alertjs': alertjs,
    'smart-board.io': smartboard,
    'lava-research-assistant': lava,
    'egytronic-pos': egytronic_pos,
    'skillstopia': skillstopia,
}

# Everything else gets a lettermark until it has a bespoke construction.
# Initials are unique per project, so no two marks repeat.
INITIALS = {
    'overload-js': 'OL', 'cortex': 'CX', 'mark-framework': 'MK', 'flag-agent': 'FL',
    'cortex-mission-control': 'HE', 'orbital-space-lab': 'IG', 'egytronic-pos-cloud': 'EC',
    'hakawy': 'HK', 'minhaj': 'MH', 'wowdgits': 'WD', 'open-design': 'OD',
    'pixellab-web': 'PX', 'aila-pixel-gui': 'AI', 'arsto': 'AR', 'manus-cli-agent': 'MC',
    'yousef-portfolio': 'YP', 'kali-desktop-simulator': 'KD', 'autotronic-builder': 'AB',
    'automax-workflow': 'AW', 'enterprise-os': 'EO', 'htmly': 'HT', 'yui-library': 'YU',
    'quotes-app': 'QA', 'yai-assistant': 'YA', 'whatsapp-daily-report': 'DR',
    'nextjs-firebase-chat-starter': 'CS', 'virtual-cloud-school': 'VS', 'panda-wok': 'PW',
    'DDS': 'DD', 'monarch-docs-engine': 'MO', 'lava-web-app': 'LU', 'egytronic-website': 'EW',
    'egytronic-platform': 'EP', 'egytronic-claw-desktop': 'CD', 'the-machine-ai-agent': 'TM',
    'webside-templates': 'WT', 'smartboard-production-ready': 'PR',
}


# The existing Cortex mark, unchanged (256 canvas, scaled to 128 by the caller).
CORTEX = '<g transform="translate(19.197 11.803) scale(0.704225)">\n    <path d="M167,23l5,1l26,14l22,12l23,13l26,14l15,9l-3,9l-13,30l-6,14l-2,2l-10-1l-44-12l-7-2l-5,0l-16,10l-6,4l-19,12l-22,14l1,3l15,10l11,6l16,10l15,9l8,4l38-15l18-7l7-2l11,23l8,16l7,15l-1,4l-22,14l-23,15l-40,26l-15,10l-8-1l-49-19L99,276l-20-8l-7-9l-8-12l-8-11l-8-12L37,208L27,194l-4-6l1-8l12-44L48,93l11-7L78,75l24-14l26-15l19-11l15-9Z" fill="#EDECEA"/>\n    <path d="M197,81l5,1l15,14l13,12l12,11l5,4l5,5l7,8l0,2l-8,1l0-2l-12,0l-40-11l-5,0l-16,10l-6,4l-19,12l-22,14l1,3l15,10l11,6l16,10l15,9l8,4l38-15l18-7l7-2l11,23l8,16l7,15l-1,4l-22,14l-23,15l-40,26l-11,7l-4-1l3-10l13-36l5-14l-5-4l-17-9l-26-16l-19-13l-8-6l-47,3l-16,1l5-9l14-20l15-23l8-13l3-3l26-16l21-13l24-14Z" fill="#FCFBFA"/>\n    <path d="M48,97l2,2l9,52l8,48l0,2l4,2l14,12l12,11l8,7l10,9l8,7l13,12l48,44l-3,1l-9-2l-47-18L99,276l-20-8l-7-9l-8-12l-8-11l-8-12L37,208L27,194l-4-6l1-8l12-44l10-36l2,0Z" fill="#F9F8F7"/>\n    <path d="M258,184l2,0l11,23l8,16l7,15l-1,4l-22,14l-23,15l-40,26l-11,7l-4-1l3-10l13-36l5-14l0-2l8-7l16-17l12-13l11-12l1-3l-7,0l3-2Z" fill="#F7F7F5"/>\n    <path d="M167,23l3,1l-2,0l-2,6L146,68l-17,32l-15,28l-3,5l-10-5L80,115L58,101l-7-4l-2,0l-2,3l1-7l11-7L78,75l24-14l26-15l19-11l15-9Z" fill="#D6D6D4"/>\n    <path d="M49,96l5,1l10,7l21,13l26,16l-4,8L69,198l1,2l-3,1l-2-9L53,121L49,99Z" fill="#EDECEA"/>\n    <path d="M133,196l30,20l25,15l18,10l1,2l-9,26l-12,32l-1,2l3,1l-3,2l-6-12l-15-33l-14-29l-16-32Z" fill="#D7D6D5"/>\n    <path d="M170,24l6,2l44,24l23,13l26,14l15,9l-1,2l-3-1l-56-4l-25-3L184,52L170,26Z" fill="#D4D4D3"/>\n    <path d="M258,184l2,0l11,23l8,16l7,15l-1,4l-3,1l0-3l-35,1l-38,0l2-4l9-9l7-8l16-17l10-11l1-3l-7,0l3-2Z" fill="#ECEBE9"/>\n  </g>'

BESPOKE["cortex"] = lambda a, b: f"<g transform=\"scale(0.5)\">{CORTEX}</g>"

IDEA = {
    'gasbase': 'A database cylinder whose front face is a Drive triangle: your data, in your own Drive.',
    'awesome-readme': 'A page with a folded corner and a check that breaks out of the frame: documentation that was verified, not just written.',
    'webside': 'Three slabs stacked upward, the top one filled: immutable versions, the live one on top.',
    'tracebook': 'An open book whose spine is a rising streak: the record of a run.',
    'names-network-manager': 'A key whose bow is a network of three nodes: access control, drawn instead of stickered.',
    'alertjs': 'A bell carrying an exclamation instead of a dot: the alert is the message.',
    'smart-board.io': 'A board with one live stroke that ends in an agent cursor: something is writing on it.',
    'lava-research-assistant': 'A flame under a lens: combustion research, not a fire icon.',
    'egytronic-pos': 'A basket built from a barcode: retail, drawn from the receipt up.',
    'skillstopia': 'Three cards fanned into a path, the last one checked: progress you can see.',
    'cortex': 'The existing Cortex mark, unchanged. The banner and preview were built around it.',
}
