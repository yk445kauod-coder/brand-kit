"""Bespoke marks for the projects that still carried a lettermark.

One construction per project, taken from what the project does. Same canvas
(128x128), same stroke weight, no shared icon."""

def dds(a, b):
    # A signage screen broadcasting to a wall of screens.
    return f'''<rect x="14" y="38" width="62" height="46" rx="7" fill="none" stroke="{a}" stroke-width="7"/>
    <path d="M26 96 H64" stroke="{a}" stroke-width="7" stroke-linecap="round"/>
    <rect x="24" y="50" width="26" height="8" rx="4" fill="{b}"/>
    <path d="M86 44 A22 22 0 0 1 86 78" fill="none" stroke="{a}" stroke-width="7" stroke-linecap="round"/>
    <path d="M98 34 A34 34 0 0 1 98 88" fill="none" stroke="{a}" stroke-width="7" stroke-linecap="round" opacity="0.6"/>'''

def aila(a, b):
    # A pixel grid with one cell lifted: an editor, not a face.
    cells = ''
    for row in range(4):
        for col in range(4):
            x, y = 26 + col * 19, 26 + row * 19
            if (row + col) % 3 == 0:
                cells += f'<rect x="{x}" y="{y}" width="15" height="15" fill="{b}"/>'
            else:
                cells += f'<rect x="{x}" y="{y}" width="15" height="15" fill="none" stroke="{a}" stroke-width="3" opacity="0.4"/>'
    return cells + f'<rect x="90" y="84" width="24" height="24" fill="{a}"/>'

def autotronic(a, b):
    # Two inputs wired into one output block: a builder assembling a flow.
    return f'''<rect x="12" y="18" width="26" height="26" rx="6" fill="none" stroke="{a}" stroke-width="7"/>
    <rect x="12" y="84" width="26" height="26" rx="6" fill="none" stroke="{a}" stroke-width="7"/>
    <path d="M38 31 H58 V67 H78 M38 97 H58 V67" fill="none" stroke="{a}" stroke-width="6" stroke-linejoin="round"/>
    <rect x="78" y="50" width="36" height="32" rx="7" fill="{b}"/>'''

def helios(a, b):
    # A sun under a crosshair: mission control for something that burns.
    return f'''<circle cx="64" cy="64" r="24" fill="{b}"/>
    <circle cx="64" cy="64" r="36" fill="none" stroke="{a}" stroke-width="6" stroke-dasharray="7 9"/>
    <path d="M64 10 V24 M64 104 V118 M10 64 H24 M104 64 H118" stroke="{a}" stroke-width="7" stroke-linecap="round"/>'''

def pos_cloud(a, b):
    # A basket with a small cloud above it: the same shop, rented by the hour.
    return f'''<path d="M28 76 H100 L90 106 H38 Z" fill="none" stroke="{a}" stroke-width="7" stroke-linejoin="round"/>
    <path d="M28 76 L22 60" stroke="{a}" stroke-width="7" stroke-linecap="round"/>
    <path d="M42 46 A12 12 0 0 1 62 40 A10 10 0 0 1 80 46 A9 9 0 0 1 78 62 H44 A10 10 0 0 1 42 46 Z" fill="{b}"/>'''


def egytronic_site(a, b):
    # A storefront under browser chrome.
    return f'''<rect x="16" y="26" width="96" height="72" rx="8" fill="none" stroke="{a}" stroke-width="7"/>
    <path d="M16 46 H112" stroke="{a}" stroke-width="6"/>
    <circle cx="27" cy="36" r="3.5" fill="{a}"/>
    <path d="M24 60 H104 V72 H24 Z" fill="{b}"/>
    <path d="M24 72 L32 84 M44 72 L52 84 M64 72 L72 84 M84 72 L92 84" stroke="{b}" stroke-width="6"/>'''

def flag_agent(a, b):
    # A flag whose field is a prompt.
    return f'''<path d="M30 16 V112" stroke="{a}" stroke-width="8" stroke-linecap="round"/>
    <path d="M30 20 H100 L86 40 L100 60 H30 Z" fill="none" stroke="{a}" stroke-width="7" stroke-linejoin="round"/>
    <path d="M46 32 L58 40 L46 48" fill="none" stroke="{b}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
    <path d="M64 48 H78" stroke="{b}" stroke-width="6" stroke-linecap="round"/>'''

def hakawy(a, b):
    # A lantern: the thing you carry stories home in.
    return f'''<path d="M64 16 V28" stroke="{a}" stroke-width="7" stroke-linecap="round"/>
    <path d="M44 40 A20 20 0 0 1 84 40" fill="none" stroke="{a}" stroke-width="7"/>
    <path d="M40 40 H88 L92 96 H36 Z" fill="none" stroke="{a}" stroke-width="7" stroke-linejoin="round"/>
    <path d="M64 56 L70 70 L86 70 L73 79 L78 94 L64 85 L50 94 L55 79 L42 70 L58 70 Z" fill="{b}"/>
    <path d="M32 104 H96" stroke="{a}" stroke-width="7" stroke-linecap="round"/>'''

def mark_fw(a, b):
    # A spec between brackets, compiled into a block.
    return f'''<path d="M44 24 L20 64 L44 104" fill="none" stroke="{a}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>
    <path d="M84 24 L108 64 L84 104" fill="none" stroke="{a}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>
    <rect x="52" y="52" width="24" height="24" rx="5" fill="{b}"/>'''

def orbital(a, b):
    # A body with two orbits and one satellite in transit.
    return f'''<circle cx="64" cy="64" r="15" fill="{b}"/>
    <ellipse cx="64" cy="64" rx="46" ry="20" fill="none" stroke="{a}" stroke-width="6" transform="rotate(-24 64 64)"/>
    <ellipse cx="64" cy="64" rx="46" ry="20" fill="none" stroke="{a}" stroke-width="6" transform="rotate(38 64 64)" opacity="0.55"/>
    <circle cx="103" cy="40" r="6" fill="{a}"/>'''

def pixellab(a, b):
    # Layers you can push around, one pixel under the pointer.
    return f'''<rect x="18" y="30" width="60" height="60" rx="8" fill="none" stroke="{a}" stroke-width="7" opacity="0.5"/>
    <rect x="34" y="42" width="60" height="60" rx="8" fill="none" stroke="{a}" stroke-width="7"/>
    <rect x="50" y="58" width="16" height="16" fill="{b}"/>'''

def quotes(a, b):
    # Two quotation blocks, drawn rather than typed.
    return f'''<path d="M24 40 H52 V68 H38 L30 82 V68 H24 Z" fill="none" stroke="{a}" stroke-width="7" stroke-linejoin="round"/>
    <path d="M70 46 H98 V74 H84 L76 88 V74 H70 Z" fill="{b}"/>'''

def portfolio(a, b):
    # A wireframe cube with a pointer.
    return f'''<path d="M64 20 L104 42 V88 L64 110 L24 88 V42 Z" fill="none" stroke="{a}" stroke-width="7" stroke-linejoin="round"/>
    <path d="M24 42 L64 64 L104 42 M64 64 V110" fill="none" stroke="{a}" stroke-width="6" opacity="0.6"/>
    <path d="M84 76 L104 96 L92 98 L96 110 L88 112 L84 100 L76 104 Z" fill="{b}"/>'''

def yui(a, b):
    # Three components and the wire between them.
    return f'''<circle cx="34" cy="38" r="15" fill="none" stroke="{a}" stroke-width="7"/>
    <rect x="78" y="24" width="30" height="28" rx="7" fill="{b}"/>
    <rect x="30" y="80" width="68" height="28" rx="14" fill="none" stroke="{a}" stroke-width="7"/>
    <path d="M49 38 H78 M64 53 V80" stroke="{a}" stroke-width="5" opacity="0.5"/>'''

def enterprise(a, b):
    # Three floors with an open door.
    return f'''<rect x="24" y="22" width="80" height="26" rx="5" fill="none" stroke="{a}" stroke-width="7"/>
    <rect x="24" y="52" width="80" height="26" rx="5" fill="none" stroke="{a}" stroke-width="7" opacity="0.7"/>
    <rect x="24" y="82" width="80" height="26" rx="5" fill="none" stroke="{a}" stroke-width="7" opacity="0.45"/>
    <rect x="56" y="34" width="16" height="74" fill="{b}"/>'''

def panda(a, b):
    # A wok on the pass: rim, steam, and chopsticks resting on the edge.
    return f'''<path d="M18 64 A46 38 0 0 0 110 64 Z" fill="none" stroke="{a}" stroke-width="7" stroke-linejoin="round"/>
    <path d="M18 64 H110" stroke="{a}" stroke-width="7" stroke-linecap="round"/>
    <path d="M50 54 C46 44 58 40 54 30 M74 54 C70 44 82 40 78 30" fill="none" stroke="{b}" stroke-width="6" stroke-linecap="round"/>
    <path d="M78 60 L110 26 M88 62 L114 30" stroke="{a}" stroke-width="6" stroke-linecap="round"/>'''

def open_design(a, b):
    # A nib inside a frame: the tool, not the gallery.
    return f'''<rect x="18" y="18" width="92" height="92" rx="12" fill="none" stroke="{a}" stroke-width="7"/>
    <path d="M64 34 L84 74 L64 94 L44 74 Z" fill="none" stroke="{b}" stroke-width="7" stroke-linejoin="round"/>
    <path d="M64 58 V94" stroke="{b}" stroke-width="5"/>'''

def minhaj(a, b):
    # A path with three milestones.
    return f'''<path d="M22 96 C42 96 42 64 64 64 C86 64 86 32 106 32" fill="none" stroke="{a}" stroke-width="7" stroke-linecap="round" stroke-dasharray="1 12"/>
    <circle cx="22" cy="96" r="9" fill="{b}"/>
    <circle cx="64" cy="64" r="9" fill="{b}"/>
    <circle cx="106" cy="32" r="9" fill="{a}"/>'''

def manus(a, b):
    # A terminal window with a prompt and a spark.
    return f'''<rect x="14" y="24" width="100" height="72" rx="9" fill="none" stroke="{a}" stroke-width="7"/>
    <path d="M14 44 H114" stroke="{a}" stroke-width="6"/>
    <path d="M32 62 L44 70 L32 78" fill="none" stroke="{b}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
    <path d="M54 78 H74" stroke="{b}" stroke-width="6" stroke-linecap="round"/>'''

def kali(a, b):
    # A monitor showing a shell.
    return f'''<rect x="16" y="22" width="96" height="62" rx="7" fill="none" stroke="{a}" stroke-width="7"/>
    <path d="M56 84 V100 M40 100 H88" stroke="{a}" stroke-width="7" stroke-linecap="round"/>
    <path d="M32 42 L44 52 L32 62" fill="none" stroke="{b}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
    <path d="M54 62 H76" stroke="{b}" stroke-width="6" stroke-linecap="round"/>'''

def automax(a, b):
    # A gear driving a chain of steps.
    return f'''<circle cx="42" cy="48" r="20" fill="none" stroke="{a}" stroke-width="7"/>
    <path d="M42 20 V28 M42 68 V76 M14 48 H22 M62 48 H70 M22 28 L28 34 M56 62 L62 68 M62 28 L56 34 M28 62 L22 68" stroke="{a}" stroke-width="6" stroke-linecap="round"/>
    <path d="M72 76 H92 V96 H72 Z" fill="none" stroke="{b}" stroke-width="6"/>
    <path d="M92 86 H106" stroke="{b}" stroke-width="6" stroke-linecap="round"/>'''

def arsto(a, b):
    # An idea becoming an agent: a bulb whose filament is a node.
    return f'''<path d="M64 16 A30 30 0 0 1 82 70 V80 H46 V70 A30 30 0 0 1 64 16 Z" fill="none" stroke="{a}" stroke-width="7" stroke-linejoin="round"/>
    <path d="M50 88 H78 M54 100 H74" stroke="{a}" stroke-width="7" stroke-linecap="round"/>
    <circle cx="64" cy="56" r="7" fill="{b}"/>
    <path d="M64 63 V70 M64 49 V42" stroke="{b}" stroke-width="5"/>'''

def daily_report(a, b):
    # A chat bubble carrying a chart.
    return f'''<path d="M20 30 H108 V84 H56 L38 102 V84 H20 Z" fill="none" stroke="{a}" stroke-width="7" stroke-linejoin="round"/>
    <path d="M36 72 V56 M52 72 V44 M68 72 V62 M84 72 V38" stroke="{b}" stroke-width="7" stroke-linecap="round"/>'''

def yai(a, b):
    # A bubble with a sparkle.
    return f'''<path d="M22 28 H106 V82 H58 L40 100 V82 H22 Z" fill="none" stroke="{a}" stroke-width="7" stroke-linejoin="round"/>
    <path d="M64 40 L70 54 L84 60 L70 66 L64 80 L58 66 L44 60 L58 54 Z" fill="{b}"/>'''

def firebase_chat(a, b):
    # A flame inside a message.
    return f'''<path d="M22 26 H106 V80 H58 L40 98 V80 H22 Z" fill="none" stroke="{a}" stroke-width="7" stroke-linejoin="round"/>
    <path d="M64 38 C72 50 78 56 78 64 A14 14 0 0 1 50 64 C50 58 56 54 58 48 C60 54 64 56 66 58 C68 50 66 44 64 38 Z" fill="{b}"/>'''

def cloud_school(a, b):
    # A cap on a cloud.
    return f'''<path d="M42 78 A14 14 0 0 1 46 52 A16 16 0 0 1 76 48 A13 13 0 0 1 86 78 Z" fill="none" stroke="{a}" stroke-width="7" stroke-linejoin="round"/>
    <path d="M36 40 L64 26 L92 40 L64 54 Z" fill="{b}"/>
    <path d="M88 42 V58" stroke="{b}" stroke-width="6" stroke-linecap="round"/>'''

def monarch(a, b):
    # A crown made of three documents.
    return f'''<path d="M24 92 L20 52 L44 68 L64 34 L84 68 L108 52 L104 92 Z" fill="none" stroke="{a}" stroke-width="7" stroke-linejoin="round"/>
    <path d="M34 76 H94" stroke="{b}" stroke-width="5"/>
    <path d="M40 84 H88" stroke="{b}" stroke-width="5"/>'''

def lava_web(a, b):
    # A browser window with a flame inside.
    return f'''<rect x="14" y="22" width="100" height="80" rx="9" fill="none" stroke="{a}" stroke-width="7"/>
    <path d="M14 42 H114" stroke="{a}" stroke-width="6"/>
    <path d="M64 52 C72 64 78 70 78 78 A14 14 0 0 1 50 78 C50 72 56 68 58 62 C60 68 64 70 66 72 C68 64 66 58 64 52 Z" fill="{b}"/>'''

def machine(a, b):
    # A gear with a node graph inside.
    return f'''<circle cx="64" cy="64" r="34" fill="none" stroke="{a}" stroke-width="7"/>
    <path d="M64 20 V30 M64 98 V108 M20 64 H30 M98 64 H108 M33 33 L40 40 M88 88 L95 95 M95 33 L88 40 M40 88 L33 95" stroke="{a}" stroke-width="6" stroke-linecap="round"/>
    <circle cx="52" cy="56" r="5" fill="{b}"/>
    <circle cx="76" cy="60" r="5" fill="{b}"/>
    <circle cx="62" cy="80" r="5" fill="{b}"/>
    <path d="M52 56 L76 60 L62 80 Z" fill="none" stroke="{b}" stroke-width="4"/>'''

def webside_templates(a, b):
    # Page templates fanned, the front one already folded.
    return f'''<g transform="rotate(-8 60 70)"><rect x="20" y="34" width="62" height="76" rx="7" fill="none" stroke="{a}" stroke-width="7" opacity="0.45"/></g>
    <g transform="rotate(-3 64 68)"><rect x="30" y="28" width="62" height="76" rx="7" fill="none" stroke="{a}" stroke-width="7" opacity="0.7"/></g>
    <path d="M44 22 H86 L108 44 V104 H44 Z" fill="none" stroke="{a}" stroke-width="7" stroke-linejoin="round"/>
    <path d="M86 22 V44 H108" fill="none" stroke="{a}" stroke-width="6"/>
    <rect x="56" y="58" width="34" height="7" rx="3.5" fill="{b}"/>
    <rect x="56" y="74" width="24" height="7" rx="3.5" fill="{b}"/>'''

MORE = {
    'DDS': dds,
    'aila-pixel-gui': aila,
    'autotronic-builder': autotronic,
    'cortex-mission-control': helios,
    'egytronic-pos-cloud': pos_cloud,
    'egytronic-website': egytronic_site,
    'flag-agent': flag_agent,
    'hakawy': hakawy,
    'mark-framework': mark_fw,
    'orbital-space-lab': orbital,
    'pixellab-web': pixellab,
    'quotes-app': quotes,
    'yousef-portfolio': portfolio,
    'yui-library': yui,
    'enterprise-os': enterprise,
    'panda-wok': panda,
    'open-design': open_design,
    'minhaj': minhaj,
    'manus-cli-agent': manus,
    'kali-desktop-simulator': kali,
    'automax-workflow': automax,
    'arsto': arsto,
    'whatsapp-daily-report': daily_report,
    'yai-assistant': yai,
    'nextjs-firebase-chat-starter': firebase_chat,
    'virtual-cloud-school': cloud_school,
    'monarch-docs-engine': monarch,
    'lava-web-app': lava_web,
    'the-machine-ai-agent': machine,
    'webside-templates': webside_templates,
}

IDEAS = {
    'DDS': 'A signage screen broadcasting to a wall of screens.',
    'aila-pixel-gui': 'A pixel grid with one cell lifted: an editor, not a face.',
    'autotronic-builder': 'Two inputs wired into one block: a builder assembling a flow.',
    'cortex-mission-control': 'A sun under a crosshair: mission control for something that burns.',
    'egytronic-pos-cloud': 'A basket with a cloud above it: the same shop, rented by the hour.',
    'egytronic-website': 'A storefront under browser chrome.',
    'flag-agent': 'A flag whose field is a prompt.',
    'hakawy': 'A lantern: the thing you carry stories home in.',
    'mark-framework': 'A spec between brackets, compiled into a block.',
    'orbital-space-lab': 'A body with two orbits and one satellite in transit.',
    'pixellab-web': 'Layers you can push around, one pixel under the pointer.',
    'quotes-app': 'Two quotation blocks, drawn rather than typed.',
    'yousef-portfolio': 'A wireframe cube with a pointer.',
    'yui-library': 'Three components and the wire between them.',
    'enterprise-os': 'Three floors with an open door.',
    'panda-wok': 'A wok, steam and two chopsticks.',
    'open-design': 'A nib inside a frame: the tool, not the gallery.',
    'minhaj': 'A path with three milestones.',
    'manus-cli-agent': 'A terminal window with a prompt and a spark.',
    'kali-desktop-simulator': 'A monitor showing a shell.',
    'automax-workflow': 'A gear driving a chain of steps.',
    'arsto': 'An idea becoming an agent: a bulb whose filament is a node.',
    'whatsapp-daily-report': 'A chat bubble carrying a chart.',
    'yai-assistant': 'A bubble with a sparkle.',
    'nextjs-firebase-chat-starter': 'A flame inside a message.',
    'virtual-cloud-school': 'A cap on a cloud.',
    'monarch-docs-engine': 'A crown made of three documents.',
    'lava-web-app': 'A browser window with a flame inside.',
    'the-machine-ai-agent': 'A gear with a node graph inside.',
    'webside-templates': 'Page templates fanned, the front one already folded.',
}

def claw(a, b):
    # A window held by a gripper: a desktop app that reaches into the machine.
    return f'''<rect x="14" y="20" width="72" height="56" rx="8" fill="none" stroke="{a}" stroke-width="7"/>
    <path d="M14 36 H86" stroke="{a}" stroke-width="5"/>
    <path d="M50 76 V88" stroke="{a}" stroke-width="7" stroke-linecap="round"/>
    <path d="M96 34 V58 M108 34 V58" stroke="{a}" stroke-width="7" stroke-linecap="round"/>
    <path d="M96 58 H108" stroke="{a}" stroke-width="7" stroke-linecap="round"/>
    <path d="M102 58 V78" stroke="{a}" stroke-width="7" stroke-linecap="round"/>
    <path d="M94 78 L102 92 L110 78" fill="{b}"/>'''

MORE['egytronic-claw-desktop'] = claw
IDEAS['egytronic-claw-desktop'] = 'A window held by a gripper: a desktop app that reaches into the machine.'
