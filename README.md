<div align="center">

<img src="generator/contact-sheet.svg" alt="the mark set" width="100%">

# brand kit

**One system, 47 projects.** A 128 px mark, a 1280x640 banner and a short
animated preview for every repository on the account - ten bespoke marks,
thirty-seven honest lettermarks, no shared icons.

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

## Status: ten bespoke marks, thirty-seven lettermarks

The first version of this kit reused twenty-two glyphs across forty-seven
projects - one icon served six repositories. That is an icon set, not an
identity, and it was the wrong answer. This version is honest about where each
mark stands.

**Bespoke constructions** - drawn once, for one project, from what it does:

| Project | Construction |
|---|---|
| gasbase | database cylinder whose front face is a Drive triangle |
| awesome-readme | page with a folded corner and a check breaking out of the frame |
| webside | three slabs stacked upward, the top one filled |
| tracebook | open book whose spine is a rising streak |
| names-network-manager | key whose bow is a network of three nodes |
| alertjs | bell carrying an exclamation instead of a dot |
| smart-board.io | board with one live stroke ending in an agent cursor |
| lava-research-assistant | flame under a lens |
| egytronic-pos | basket built from a barcode |
| skillstopia | three cards fanned into a path, the last one checked |
| cortex | the existing mark, unchanged, with banner and preview built around it |
| overload-js | bars that outlive the sample (shipped earlier, kept) |

**Lettermarks** - the other thirty-five projects carry their own initials in the
same tile. A lettermark is a real identity type, but here it is a placeholder:
the project's `brand/README.md` says so in one sentence, and no two projects
share one. They exist so that no repository wears another repository's icon
while it waits for a construction of its own.

Next: replace lettermarks with constructions, in batches, starting with the
projects that are actually read.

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
