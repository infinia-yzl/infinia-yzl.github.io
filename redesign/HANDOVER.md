# infinia.space redesign: handover notes

Last updated: 23 Dec 2026. Branch: `claude/lucid-maxwell-bj6c39`.

The redesign lives in a single-file HTML draft. The Next.js app in `src/` has not changed yet. Porting the draft into Next.js is the main remaining job, and it should start only when Isaac asks for it.

## Where everything is

### Files in this folder

| File | What it is |
| --- | --- |
| `infinia-site.html` | The current site draft (version 45 of the published artifact). Treat it as the source of truth for the design. |
| `tools/base-v43.html` | Version 43 of the published artifact, as served (its first line is the host's document skeleton). |
| `tools/milo_site.py` | A patch script that turns `base-v43.html` into `infinia-site.html`. It adds the Open source maturity meter, Writing with Milo, both entries, the motif shift and the linked sources. Run: `python3 -I tools/milo_site.py tools/base-v43.html out.html`. The output matches `infinia-site.html` byte for byte. |
| `tools/check.js`, `tools/check3.js` | Playwright checks used for the renders (desktop, phone width, motif shift at several scroll points). Usage: `node check.js <abs path to html> <out dir>`. |

The original Python generator (`build_site.py` with its round patches) was lost when the container restarted. Make future changes by editing `milo_site.py` and re-running it, or by editing `infinia-site.html` directly.

### Artifacts on claude.ai (private to Isaac)

| Artifact | Link |
| --- | --- |
| Site draft | https://claude.ai/artifact/UoQ9e4aNwubEVmuPe3C2NR |
| Writing canvas (journal, Faith entry, topic motifs, cross variants) | https://claude.ai/artifact/R7tHFqPHA7atBURAwKrHq2 |
| Journey technologies canvas (belt options, Open source maturity board "E") | https://claude.ai/artifact/91P6766212WaUiNU2VfCRE |
| Infinia design system | https://claude.ai/artifact/L9u6TqCP75qfpwnDQm7qDq |

### Claude Docs (articles)

| Doc | Link | State |
| --- | --- | --- |
| The third option (Faith) | https://claude.ai/artifact/6jVP7h78LhECPVopPapiCe | Older essay version. The site uses the notes and Milo version from the writing canvas. |
| Aligned to what? (AI, merged with Hope) | https://claude.ai/artifact/4hJfsWveF4boz3FoDArDzT | Current: Isaac's 8 notes, Milo's reflection, sources. The site matches it. |
| An anchor in the age of AI | https://claude.ai/artifact/ABu3E9CXYS6TyQBH9Nv3bN | Superseded by "Aligned to what?". Kept for reference. |
| Microgames are coming | https://claude.ai/artifact/TZZf4quw83SmkYLpkfH8Zz | My draft only. Isaac has not given any notes yet. Not on the site. |

## Site structure (draft)

Hero, then 01 Open source, 02 Journey, 03 Writing, then Contact. A dotted 3D planet with a moon per section sits on the right. The style is black and white with a sci-fi HUD look. Parallax respects reduced motion.

- **Open source:** the text under the title reads "I build these hobby projects in my own time with AI workflows that I steer. Most of them are young, so I treat them as experiments." Each card has a maturity meter (Prototype, Experimental, Beta, Stable). OpenTierBoy is Beta, with a note that Isaac wrote its first version by hand before an AI revamp reworked large parts of it. OpenSculptBoy is Experimental and OpenSquireBoy is Prototype. Stable stays empty until Isaac says a project has earned it.
- **Journey:** a timeline of roles with stack lines and an asteroid belt of technologies (springs, labels, hover links). The current Zenu role text was settled with Isaac. Avoid boastful wording.
- **Writing with Milo:** the subtitle reads "A shared notebook on faith, AI, software and games." The journal and entry pages always open as a light page.

## How a Writing entry works

1. Isaac gives a title and a few points.
2. Claude and Isaac tidy the points lightly. Isaac's wording stays wherever possible.
3. Milo, Isaac's AI assistant (Claude writing as Milo), writes a reflection in the first person about Isaac's notes ("I think Isaac means …"). The reflection never addresses Isaac as "you", never refers to the page layout, and never implies that Milo is mortal.
4. Milo opens with one line about his motive. Example: "I'm Milo, Isaac's AI assistant. I wanted to think through what Isaac wrote and add a few thoughts of my own."
5. Milo may push back gently. He ends with "Milo · Still wondering" and two questions.

Page design: Isaac's notes are set in Caveat handwriting on a ruled exercise-book page. The notes start folded, with a turned-down corner, and unfold on click. Milo's reflection uses EB Garamond with a drop cap. Part openings show a small motif, the numeral between dotted rules and an italic title. Isaac's note numbers sit in the left margin. Sources sit in the right margin, each with a short title, a quotation and a link.

Topic motifs, all drawn in dots, with nested layers that grow larger and fainter until they leave the page:

| Topic | Motif | Accent |
| --- | --- | --- |
| Faith | Radiant stars | `#8c6414` |
| AI | Lensed grid | `#0b6e74` |
| Software | Stacked planes | `#2d5ba6` |
| Open source | Branches | `#2f6f3e` |
| Gaming | Corridor | `#5b45b5` |
| Everything else | Rings | black |

In "Aligned to what?", the AI motif crossfades into the Faith stars, and the accent blends from teal to gold, as Part II "Our own choices" rises up the screen. The script sets `--shift` from the part marked `data-shift-point`. Catechism links go to St Charles Borromeo's per-paragraph pages, for example `https://www.scborromeo.org/ccc/para/1865.htm`.

Part headings are short phrases taken from the text. Isaac finds invented poetic headings clichéd. Isaac capitalises "Him" for God.

## Isaac's writing rules (hard rules, for all copy and replies)

```
- Never use contrastive negatives: "X, not Y", "rather than", "instead of", "neither ... nor", "not only ... but also". State the positive point only.
- Use Cambridge English grammar and simple, consistent vocabulary.
- Every sentence has a subject, a finite verb, and any object the meaning needs.
- Form negatives with an auxiliary plus "not" and use "any". Avoid no, none, nothing, nobody, nowhere, and never after a verb.
- Avoid groups of exactly three (sentences, fragments, adjectives, list items). Avoid two short statements followed by a negation. Join related ideas with conjunctions.
- Name nouns explicitly. Avoid "the former" and "the latter".
- Banned words: carry, carries, carried, carrying.
- Use any content verb or connector at most twice per response. Vary reporting verbs and consequence links.
- Describe things literally. Use personification only in requested fiction.
```

Added during this work:

- Avoid ", and".
- Avoid the words "naming" and "names".
- Subtitles must avoid sounding AI-patterned or too on the nose.
- Never instruct the reader in site copy.
- Use they/them for anyone whose pronouns are not stated. Milo is "he".

## Open items

- **"Aligned to what?":** the subtitle is still the old draft line, "Every aligned system serves someone's idea of the good." The topic is AI, and Faith is also possible.
- **The Faith Doc:** it does not match the site version (notes plus Milo). It could be restructured to match.
- **The two Docs:** their source lists do not have the links that the site has.
- **Microgames:** the article needs Isaac's own notes.
- **Unanswered question:** should the Zynesis and Accenture rocks be active?
- **Older journal items:** the two AI notes and the "Parallax that respects the reader" post (a "Draft by Claude" placeholder) are still on the journal page.
- **Next.js port:** port the draft into the Next.js app when Isaac asks. Commit and push only when asked, and do not open a pull request unless asked.
