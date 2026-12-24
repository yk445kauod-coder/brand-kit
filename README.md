<div align="center">

<img src="generator/contact-sheet.svg" alt="the mark set" width="100%">

# brand kit

**One system, 47 projects.** A 128 px mark, a 1280x640 banner and a short
animated preview for every repository on the account - ten bespoke marks,
41 bespoke marks, no shared icons and no lettermarks.

</div>

---

## The system

A set of repositories reads as one studio only if the identity behaves the same
way everywhere. So the layout is fixed and the projects differ in three things:
accent colour, glyph and words.

| Element | Rule |
|---|---|
| Mark | 128x128, rounded 26 px ink tile, 3-5 primitives, 10 px strokes, one accent |
| Banner | 1280x640, ink gradient, faint 4x4 grid, wordmark auto-fitted to 800 px |
| Preview | 640x360, SMIL only - no JS, no video, plays inside a README |
| Chips | language, licence and one true fact taken from the repository |
| Type | system sans for display, mono for numbers and tags |

No shadows, no bevels, no glow, no stock illustration. If a mark needs a
gradient to read, it is the wrong mark.

## Status: 41 bespoke marks, zero lettermarks

The first pass reused twenty-two glyphs across forty-seven projects. The second
pass replaced them with lettermarks, which is a placeholder wearing a suit. This
pass draws a construction for every project the kit covers: 41 marks, one idea
each, no two shapes alike.

| Project | Construction |
|---|---|
| DDS | signage screen broadcasting to a wall of screens |
| aila-pixel-gui | pixel grid with one cell lifted |
| alertjs | bell carrying an exclamation |
| arsto | bulb whose filament is a node |
| automax-workflow | gear driving a chain of steps |
| autotronic-builder | two inputs wired into one block |
| awesome-readme | page with a folded corner and a check breaking out |
| cortex | the project's own mark, untouched |
| cortex-mission-control | sun under a crosshair |
| egytronic-claw-desktop | window held by a gripper |
| egytronic-pos | basket built from a barcode |
| egytronic-pos-cloud | basket with a cloud above it |
| egytronic-website | storefront under browser chrome |
| enterprise-os | three floors with an open door |
| flag-agent | flag whose field is a prompt |
| hakawy | lantern |
| kali-desktop-simulator | monitor showing a shell |
| lava-web-app | browser window with a flame inside |
| manus-cli-agent | terminal window with a prompt and a spark |
| mark-framework | spec between brackets, compiled into a block |
| minhaj | path with three milestones |
| monarch-docs-engine | crown made of three documents |
| nextjs-firebase-chat-starter | flame inside a message |
| open-design | nib inside a frame |
| orbital-space-lab | body with two orbits and one satellite |
| panda-wok | wok, steam and chopsticks |
| pixellab-web | layers with one pixel under the pointer |
| quotes-app | two quotation blocks, drawn |
| skillstopia | three cards fanned, the last one checked |
| the-machine-ai-agent | gear with a node graph inside |
| virtual-cloud-school | cap on a cloud |
| webside-templates | templates fanned, the front one folded |
| whatsapp-daily-report | chat bubble carrying a chart |
| yai-assistant | bubble with a sparkle |
| yousef-portfolio | wireframe cube with a pointer |
| yui-library | three components and the wire between them |

Each mark is 3-5 primitives on a 128 px tile, one accent, no effects, and it
has to survive being read at 32 px. Three were redrawn after that check: the
first webside stacked into a block, the first names bow read as noise, and the
first wok had its chopsticks crossing the bowl.

## Where this kit was removed again

Nine repositories already carried their own identity, and the first pass wrote
over or duplicated it. Those kits were reverted; the projects keep their own
marks:

| Repository | What it already had |
|---|---|
| gasbase | `site/brand/` - logo, mark in nine sizes, og image, zip |
| webside | `public/icons/` - icon.svg, 192/512, maskable |
| tracebook | `web/public/brand/` - book-mark.svg, logo.png |
| smart-board.io | `brand-assets/logo/` plus the Tauri icon set |
| htmly | `logo.svg` |
| lava-research-assistant | `web/public/logo*.png` |
| wowdgits | `public/icon.svg` |
| egytronic-platform | `public/assets/img/brand-mark.png` |
| names-network-manager | reverted at the owner's request |

The rule that came out of it: before drawing anything, look for an existing
logo in `brand/`, `assets/`, `public/` and `site/`. If there is one, the job is
to build around it, not to replace it.

Thirty-six repositories carry this kit today.

## What is in `kits/`

One folder per repository, each with `logo-mark.svg`, `banner.svg`,
`demo.svg` and a `README.md` explaining its tokens and the idea behind the
mark. `cortex` ships without a new `logo-mark.svg`: that project already has a
mark and this kit only adds a banner and a preview around it.

## Regenerating

```bash
cd generator
python3 generate.py ../kits projects.json   # assets only
python3 sheet.py                            # contact sheet
```

`build.py` refetches repository metadata (language, licence, description) and
needs a token; `projects.json` is committed so regeneration does not.

## Honesty rule

The banner carries facts from the repository - language, licence, and one
statement that is already in its description. No invented metrics, no
invented stars, no "trusted by". If a project is a prototype, the words say so.

## Licence

MIT - see [LICENSE](LICENSE). The marks are for these projects; reuse the
system, not the identities.
