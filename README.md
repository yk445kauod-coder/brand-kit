<div align="center">

<img src="generator/contact-sheet.svg" alt="the mark set" width="100%">

# brand kit

**One system, 47 projects.** A 128 px mark, a 1280x640 banner and a short
animated preview for every repository on the account.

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

## Why the marks look related but not identical

Each glyph is built from the same vocabulary - rect, line, circle, arc - and
chosen for what the project actually does:

| Glyph | Used for | Idea |
|---|---|---|
| bars | overload | load that outlives the sample |
| brackets | cortex, htmly | a language, a tag |
| grid | gasbase, wowdgits, yui | a sheet, a kit |
| lines | awesome-readme, mark | a document, verified |
| stack | webside, enterprise-os, egytronic-* | versions, pages |
| nodes | names, autotronic, automax | a network, a flow |
| book | tracebook, hakawy, minhaj | something read |
| cart | egytronic-pos, panda-wok | commerce |
| board | smart-board.io, DDS | a surface someone writes on |
| orbit | orbital-space-lab, lava | research around one question |
| terminal | manus, portfolio, kali | the smallest interface |
| pixel | pixellab, aila | art at favicon resolution |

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
