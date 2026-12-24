"""Glyph library: every mark is 3-5 primitives on a 128x128 canvas."""

W = 10  # stroke width

def bars(a, b):
    return f'''<g fill="{a}">
      <rect x="26" y="74" width="14" height="30" rx="3"/>
      <rect x="48" y="60" width="14" height="44" rx="3"/>
      <rect x="70" y="42" width="14" height="62" rx="3"/>
      <rect x="92" y="24" width="14" height="80" rx="3"/>
    </g>
    <path d="M24 92 L104 24" stroke="{b}" stroke-width="7" stroke-linecap="round" opacity="0.9"/>'''

def stack(a, b):
    return f'''<g fill="none" stroke="{a}" stroke-width="{W}" stroke-linejoin="round">
      <rect x="24" y="52" width="80" height="52" rx="10"/>
      <path d="M34 38 L94 38" stroke-linecap="round"/>
      <path d="M44 24 L84 24" stroke-linecap="round" opacity="0.6"/>
    </g>
    <circle cx="92" cy="80" r="7" fill="{b}"/>'''

def grid(a, b):
    return f'''<g fill="none" stroke="{a}" stroke-width="{W}" stroke-linejoin="round">
      <rect x="24" y="24" width="36" height="36" rx="8"/>
      <rect x="68" y="24" width="36" height="36" rx="8"/>
      <rect x="24" y="68" width="36" height="36" rx="8"/>
    </g>
    <rect x="68" y="68" width="36" height="36" rx="8" fill="{b}"/>'''

def lines(a, b):
    return f'''<g stroke="{a}" stroke-width="{W}" stroke-linecap="round">
      <path d="M26 32 H102"/>
      <path d="M26 56 H86"/>
      <path d="M26 80 H70"/>
    </g>
    <path d="M74 96 L86 108 L104 82" fill="none" stroke="{b}" stroke-width="{W}" stroke-linecap="round" stroke-linejoin="round"/>'''

def nodes(a, b):
    return f'''<g stroke="{a}" stroke-width="7" stroke-linecap="round">
      <path d="M34 92 L64 40"/>
      <path d="M64 40 L96 78"/>
      <path d="M34 92 L96 78"/>
    </g>
    <circle cx="34" cy="92" r="10" fill="{b}"/>
    <circle cx="64" cy="40" r="12" fill="{a}"/>
    <circle cx="96" cy="78" r="9" fill="{b}"/>'''

def bell(a, b):
    return f'''<path d="M64 24 C46 24 38 40 38 58 V74 L28 88 H100 L90 74 V58 C90 40 82 24 64 24 Z"
      fill="none" stroke="{a}" stroke-width="{W}" stroke-linejoin="round"/>
    <path d="M52 98 C54 106 74 106 76 98" fill="none" stroke="{a}" stroke-width="{W}" stroke-linecap="round"/>
    <circle cx="94" cy="38" r="8" fill="{b}"/>'''

def flag(a, b):
    return f'''<path d="M38 104 V26" stroke="{a}" stroke-width="{W}" stroke-linecap="round"/>
    <path d="M38 32 C58 20 74 44 96 32 V68 C74 80 58 56 38 68 Z" fill="{b}"/>
    <circle cx="38" cy="104" r="6" fill="{a}"/>'''

def sun(a, b):
    return f'''<circle cx="64" cy="64" r="24" fill="none" stroke="{a}" stroke-width="{W}"/>
    <g stroke="{a}" stroke-width="7" stroke-linecap="round">
      <path d="M64 20 V30"/><path d="M64 98 V108"/>
      <path d="M20 64 H30"/><path d="M98 64 H108"/>
      <path d="M33 33 L40 40"/><path d="M88 88 L95 95"/>
      <path d="M95 33 L88 40"/><path d="M40 88 L33 95"/>
    </g>
    <circle cx="64" cy="64" r="9" fill="{b}"/>'''

def flame(a, b):
    return f'''<path d="M64 20 C82 44 96 54 96 74 A32 32 0 0 1 32 74 C32 58 44 50 52 38 C54 52 60 56 66 60 C72 48 68 34 64 20 Z"
      fill="none" stroke="{a}" stroke-width="{W}" stroke-linejoin="round"/>
    <circle cx="64" cy="82" r="8" fill="{b}"/>'''

def book(a, b):
    return f'''<path d="M64 40 C52 30 38 30 26 34 V96 C38 92 52 92 64 102 C76 92 90 92 102 96 V34 C90 30 76 30 64 40 Z"
      fill="none" stroke="{a}" stroke-width="{W}" stroke-linejoin="round"/>
    <path d="M64 40 V102" stroke="{a}" stroke-width="6" opacity="0.7"/>
    <circle cx="88" cy="60" r="7" fill="{b}"/>'''

def terminal(a, b):
    return f'''<rect x="22" y="30" width="84" height="68" rx="10" fill="none" stroke="{a}" stroke-width="{W}"/>
    <path d="M38 54 L52 66 L38 78" fill="none" stroke="{b}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>
    <path d="M60 80 H88" stroke="{a}" stroke-width="7" stroke-linecap="round"/>'''

def receipt(a, b):
    return f'''<path d="M32 24 H96 V104 L84 96 L72 104 L60 96 L48 104 L32 96 Z" fill="none" stroke="{a}" stroke-width="{W}" stroke-linejoin="round"/>
    <g stroke="{b}" stroke-width="6" stroke-linecap="round">
      <path d="M44 44 H84"/><path d="M44 60 H74"/><path d="M44 76 H64"/>
    </g>'''

def board(a, b):
    return f'''<rect x="20" y="28" width="88" height="60" rx="8" fill="none" stroke="{a}" stroke-width="{W}"/>
    <path d="M64 88 V104" stroke="{a}" stroke-width="7" stroke-linecap="round"/>
    <path d="M40 100 H88" stroke="{a}" stroke-width="7" stroke-linecap="round"/>
    <path d="M38 72 C50 44 62 76 76 46 C82 34 90 40 92 36" fill="none" stroke="{b}" stroke-width="6" stroke-linecap="round"/>'''

def chat(a, b):
    return f'''<path d="M24 44 C24 34 32 26 42 26 H86 C96 26 104 34 104 44 V72 C104 82 96 90 86 90 H58 L36 106 V90 C28 88 24 82 24 74 Z"
      fill="none" stroke="{a}" stroke-width="{W}" stroke-linejoin="round"/>
    <g fill="{b}"><circle cx="48" cy="58" r="5"/><circle cx="64" cy="58" r="5"/><circle cx="80" cy="58" r="5"/></g>'''

def orbit(a, b):
    return f'''<circle cx="64" cy="64" r="18" fill="{a}"/>
    <ellipse cx="64" cy="64" rx="42" ry="20" fill="none" stroke="{b}" stroke-width="6" transform="rotate(-24 64 64)"/>
    <circle cx="100" cy="44" r="7" fill="{b}"/>'''

def pixel(a, b):
    return f'''<g fill="{a}">
      <rect x="28" y="28" width="30" height="30"/>
      <rect x="62" y="28" width="30" height="30" opacity="0.55"/>
      <rect x="28" y="62" width="30" height="30" opacity="0.55"/>
    </g>
    <rect x="62" y="62" width="30" height="30" fill="{b}"/>'''

def brackets(a, b):
    return f'''<g fill="none" stroke="{a}" stroke-width="{W}" stroke-linecap="round" stroke-linejoin="round">
      <path d="M46 26 L26 64 L46 102"/>
      <path d="M82 26 L102 64 L82 102"/>
    </g>
    <circle cx="64" cy="64" r="7" fill="{b}"/>'''

def wave(a, b):
    return f'''<path d="M20 72 C32 48 44 48 56 64 C68 80 80 80 92 56 C98 44 104 44 108 48"
      fill="none" stroke="{a}" stroke-width="{W}" stroke-linecap="round"/>
    <circle cx="92" cy="56" r="7" fill="{b}"/>'''

def gauge(a, b):
    return f'''<path d="M24 92 A40 40 0 0 1 104 92" fill="none" stroke="{a}" stroke-width="{W}" stroke-linecap="round"/>
    <path d="M64 92 L88 56" stroke="{b}" stroke-width="7" stroke-linecap="round"/>
    <circle cx="64" cy="92" r="7" fill="{a}"/>'''

def spark(a, b):
    return f'''<path d="M64 20 L72 52 L104 60 L72 68 L64 100 L56 68 L24 60 L56 52 Z" fill="none" stroke="{a}" stroke-width="{W}" stroke-linejoin="round"/>
    <circle cx="64" cy="60" r="6" fill="{b}"/>'''

def map(a, b):
    return f'''<path d="M24 34 L48 24 L80 36 L104 26 V94 L80 104 L48 92 L24 102 Z" fill="none" stroke="{a}" stroke-width="{W}" stroke-linejoin="round"/>
    <path d="M48 24 V92 M80 36 V104" stroke="{a}" stroke-width="6" opacity="0.6"/>
    <circle cx="64" cy="64" r="7" fill="{b}"/>'''

def cart(a, b):
    return f'''<path d="M24 30 H36 L46 78 H92 L102 44 H40" fill="none" stroke="{a}" stroke-width="{W}" stroke-linecap="round" stroke-linejoin="round"/>
    <circle cx="52" cy="96" r="7" fill="{b}"/>
    <circle cx="88" cy="96" r="7" fill="{b}"/>'''

def calendar(a, b):
    return f'''<rect x="24" y="30" width="80" height="70" rx="8" fill="none" stroke="{a}" stroke-width="{W}"/>
    <path d="M24 50 H104" stroke="{a}" stroke-width="6"/>
    <path d="M44 22 V36 M84 22 V36" stroke="{a}" stroke-width="7" stroke-linecap="round"/>
    <rect x="72" y="64" width="18" height="18" rx="4" fill="{b}"/>'''

def pen(a, b):
    return f'''<path d="M28 100 L40 68 L84 24 L104 44 L60 88 Z" fill="none" stroke="{a}" stroke-width="{W}" stroke-linejoin="round"/>
    <path d="M40 68 L60 88" stroke="{a}" stroke-width="6" opacity="0.7"/>
    <circle cx="94" cy="94" r="8" fill="{b}"/>'''

def lock(a, b):
    return f'''<rect x="30" y="58" width="68" height="46" rx="10" fill="none" stroke="{a}" stroke-width="{W}"/>
    <path d="M44 58 V44 A20 20 0 0 1 84 44 V58" fill="none" stroke="{a}" stroke-width="{W}" stroke-linecap="round"/>
    <circle cx="64" cy="80" r="7" fill="{b}"/>'''

GLYPHS = {
    'bars': bars, 'stack': stack, 'grid': grid, 'lines': lines, 'nodes': nodes,
    'bell': bell, 'flag': flag, 'sun': sun, 'flame': flame, 'book': book,
    'terminal': terminal, 'receipt': receipt, 'board': board, 'chat': chat,
    'orbit': orbit, 'pixel': pixel, 'brackets': brackets, 'wave': wave,
    'gauge': gauge, 'spark': spark, 'map': map, 'cart': cart,
    'calendar': calendar, 'pen': pen, 'lock': lock,
}
