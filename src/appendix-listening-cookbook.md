# The Appendix Listening Cookbook

*Melon Cave · 2026-12-24 · [ElevenReader](https://elevenreader.io/) for the 33 two-part dream appendices today; [herdr](https://herdr.dev/) + [pi](https://pi.dev/) for the room behind the library next.*

**Start here at 04:30.** From the repo root:

```bash
python3 tools/appendix_to_listening.py dreams/2026-12-23-the-overdue-estimate-appendix.md
# → listening/2026-12-23-the-overdue-estimate-appendix/appendix.speech.txt
# Open elevenreader.io → + → Upload a file → choose the .txt → pick a voice → Play.
```

Upload it in [ElevenReader](https://elevenreader.io/) — plans and prices are at [elevenreader.io/pricing](https://elevenreader.io/pricing) — then **+ → Upload a file** → the `.txt` → voice → Play. Done when the first minute says “Appendix: The Overdue Estimate: Deep Dive and Annotated Bibliography” and never says “dollar”, “backslash”, “pipe” or a URL. That is the whole cookbook in one command. The rest is the why, the variations, and how the same files feed pi.

---

## The recipes

| # | Recipe | Command or move | Done when |
|---|---|---|---|
| 1 | **Listen to one appendix** | `python3 tools/appendix_to_listening.py dreams/<file>-appendix.md`; [upload the `.txt`](https://elevenlabs.io/docs/help-center/product/mobile-apps/elevenreader/how-to-guides-for-elevenreader/how-do-i-add-content-to-elevenreader) | First 60 seconds clean; title, heading and numbers sound right |
| 2 | **Listen section by section** | Add `--split`; upload `00-…` … `NN-…` | Each file stands alone; you can jump to §7 or §8 Part G |
| 3 | **Fix a mispronounced term** | Add it to a JSON lexicon; rerun with `--lexicon` | Term is right on the first pass, not after five hours |
| 4 | **Take it offline** | [ElevenReader Ultra](https://elevenreader.io/pricing): [Download for offline listening](https://elevenlabs.io/docs/help-center/product/mobile-apps/elevenreader/how-to-guides-for-elevenreader/how-do-offline-downloads-work) | 20 h/day, 150 h/month, stored 60 days |
| 5 | **Explain one bibliography entry** | In pi: `/explain-appendix dreams/<file>-appendix.md <question>` | Brief written under `dreams/companions/<slug>/`, cites §/Part |
| 6 | **Work the math** | Ask pi to redo a worked example with your own numbers | Numbers on paper match the formula in §2 |
| 7 | **Diagram a mechanism** | Ask for `.mmd` + `.svg` + alt text under `diagrams/` | SVG opens in mdBook; every number traced to a section |
| 8 | **Verify the links** | Ask pi to check every URL/arXiv ID and date the note | `verification-YYYY-MM-DD.md`; failures marked |
| 9 | **Turn an answer into audio** | Run the converter on the companion `.md` and upload | Answer is listenable on the next walk |
| 10 | **Write the next appendix ready for both** | Follow the conventions in §5 and the template | `grep` gate clean; companion block present |

---

## 1. What ElevenReader is and what it costs

[ElevenReader](https://elevenreader.io/) is [ElevenLabs’ text-to-speech reading app](https://elevenlabs.io/docs/help-center/product/mobile-apps/elevenreader/what-is-elevenreader): iPhone, iPad, Android, web at [elevenreader.io](https://elevenreader.io/), plus a [Chrome extension](https://elevenlabs.io/docs/help-center/product/mobile-apps/elevenreader/how-to-guides-for-elevenreader/how-does-the-elevenreader-chrome-extension-work). It is powered by [Eleven v4](https://elevenlabs.io/text-to-speech-api), has 1,000+ voices and 90+ languages, syncs web and mobile, and plays up to 4.0x with bookmarks and a sleep timer. It is **not** an ebook store only — its job here is reading your own uploaded files.

### Facts that decide the workflow (checked 2026-12-24; [plans and pricing](https://elevenreader.io/pricing))

| Fact | What it means for an appendix |
|---|---|
| Upload formats: `.epub`, `.pdf`, `.txt`, `.html`, `.docx` ([help center](https://elevenlabs.io/docs/help-center/product/mobile-apps/elevenreader/how-to-guides-for-elevenreader/how-do-i-add-content-to-elevenreader)); [up to 500 pages](https://elevenlabs.io/docs/help-center/product/mobile-apps/elevenreader/what-is-the-maximum-file-length-supported-in-elevenreader) | Use `.txt` from the converter. Do not rely on `.md`: the [marketing page](https://elevenreader.io/) mentions Markdown, the help-center upload list does not. |
| [Importing or opening a document costs nothing](https://elevenlabs.io/docs/help-center/product/mobile-apps/elevenreader/how-to-guides-for-elevenreader/how-do-elevenreader-hours-work); hours are spent on the **first Play** that generates audio | Edit and regenerate all you want before Play. Once generated, re-listening the same audio costs no hours. |
| [Free plan](https://elevenreader.io/pricing): 10 hours/month, 1,000+ voices, 4x speed, sync, bookmarks, sleep timer | The whole 33-appendix set is ~5.2 h at 1.0x — it fits free once, with ~4.8 h to spare. |
| Hours are stated at 1.0x; faster playback consumes hours faster | Treat 2x as roughly double the hour cost. Listen at 1.0–1.25x when you care about the math; save 1.5–2x for prose passes. |
| [Ultra](https://elevenreader.io/pricing): $11/month or $99/year ($8.25/month annual), 3-day trial; 24 h/day cap at 1.0x; [offline downloads](https://elevenlabs.io/docs/help-center/product/mobile-apps/elevenreader/how-to-guides-for-elevenreader/how-do-offline-downloads-work) 20 h/day and 150 h/month; [custom voices](https://elevenlabs.io/docs/help-center/product/mobile-apps/elevenreader/how-to-guides-for-elevenreader/how-can-i-create-my-own-voices-in-elevenreader); [Character Voices](https://elevenlabs.io/docs/help-center/product/mobile-apps/elevenreader/how-to-guides-for-elevenreader/how-to-use-character-voices-in-elevenreader); smarter imports that skip headers/footers | Buy only for offline walking, a custom narrator, or cleaner DOCX/HTML imports. Not needed to start. |
| [Ultra and free hours](https://elevenlabs.io/docs/help-center/product/mobile-apps/elevenreader/how-to-guides-for-elevenreader/how-do-elevenreader-hours-work): purchased/plan hours expire after 12 months; free 10 h reset monthly; soonest-expiring used first | Don’t hoard hour packs. |
| [ElevenReader cannot export audio](https://elevenreader.io/pricing); audio stays in the app. [Offline downloads](https://elevenlabs.io/docs/help-center/product/mobile-apps/elevenreader/how-to-guides-for-elevenreader/how-do-offline-downloads-work) last 60 days and are removed on sign-out | If you need MP3 files you own, that is ElevenLabs web/API, not Reader. |
| ElevenReader plans are **separate** from [ElevenLabs API plans](https://elevenlabs.io/pricing/api) | An ElevenLabs API subscription does not grant ElevenReader Ultra hours. |
| ElevenReader Ultra cannot be shared across accounts | One listener, one account. |

### Cost for this corpus

Measured by running the converter over all 33 `dreams/*-appendix.md` files on 2026-12-24:

| Measure | Whole set | One example: The Overdue Estimate |
|---|---:|---:|
| Source words | 45,943 | 4,595 |
| Spoken words after conversion | 46,941 | 4,650 |
| Characters (what an API bills) | 300,363 | 30,593 |
| Audio at 150 wpm, 1.0x | 5.2 h | 31.0 min |
| [ElevenReader Free](https://elevenreader.io/pricing) (10 h/mo) | fits once at 1.0x | fits ~19 times |
| [ElevenLabs API](https://elevenlabs.io/pricing/api), Eleven v4 at $0.08/1k chars | ~$24.03 | ~$2.45 |
| ElevenLabs API, v4 Turbo at $0.04/1k chars | ~$12.01 | ~$1.22 |

API prices read 2026-12-24 on the [ElevenLabs API pricing page](https://elevenlabs.io/pricing/api), excluding tax; request limits are 10,000 characters for v4 and 40,000 for Flash/Turbo. ElevenReader is the cheap default; the API is only for exportable files or a non-Reader pipeline.

### Why not upload the raw `.md`?

Because it reads the markup out loud: “hash hash Section”, “asterisk asterisk”, “pipe”, “dollar backslash frac a over b dollar”, and every `https://…`. A 30-second test on a short appendix is enough to hear it. The written Markdown stays the source of truth; the `.txt` is a derived view.

### Other tools, and when to switch

| Tool | Fit for an appendix | Catch |
|---|---|---|
| **[ElevenReader](https://elevenreader.io/)** | primary: faithful TTS of your converted script; sync, bookmarks, offline on Ultra | no export; hours; needs clean `.txt` for math/tables |
| **[ElevenLabs web/API](https://elevenlabs.io/)** | MP3 you own and can play anywhere; same voices | per-character cost; separate plan; you manage chunks/char limits |
| **[NotebookLM Audio Overview](https://notebooklm.google.com/)** | two-host discussion for an overview of sources | generative, omits and paraphrases; never use it as the authoritative reading of the math |
| **Local TTS ([Piper](https://github.com/rhasspy/piper), [Kokoro](https://github.com/hexgrad/kokoro), etc.)** | later, offline, fully owned | install and tune; a new loop; not needed now |

---

## 2. Recipe: `Appendix.md` → speakable `.txt`

The converter is [`tools/appendix_to_listening.py`](https://github.com/MelonCave/meloncave.github.io/blob/main/tools/appendix_to_listening.py), Python 3 stdlib only, no installs. It was run against all 33 current appendices: zero residual raw LaTeX, dollar signs, pipes, Markdown bold markers or URLs.

```bash
# one file (default)
python3 tools/appendix_to_listening.py dreams/2026-12-23-the-overdue-estimate-appendix.md

# one file per ## section, for jumping by section
python3 tools/appendix_to_listening.py dreams/2026-12-23-the-overdue-estimate-appendix.md --split

# see it without writing files
python3 tools/appendix_to_listening.py dreams/2026-12-23-the-overdue-estimate-appendix.md --stdout

# add pronunciations without editing the script
python3 tools/appendix_to_listening.py dreams/<file>-appendix.md --lexicon tools/listening-lexicon.json
```

Output goes to `listening/<stem>/` (gitignored derived data) with `appendix.speech.txt` or `00-opening.txt`, `01-…`, `02-…`, plus `MANIFEST.md` (source, date, words, estimated minutes, residual check).

### What the converter changes

| Markdown source | Spoken output |
|---|---|
| `# Appendix — Title` | `Appendix: Title.` |
| `## 3. The language…` | `Section 3. The language…` |
| `### A. Standards…` | `Part A. Standards…` |
| `**bold**`, `*italic*`, `` `code` `` | plain words |
| `[label](https://…)` | the label; a bare URL becomes `domain dot tld` |
| A Markdown table | one sentence per row, `Header: cell. Header: cell.` |
| `$0.10/0.90 = 1/9 = 0.111$` | “0.10 over 0.90 equals 1 over 9 equals 0.111” |
| `$P(H\mid E)$` | “probability of H given E” |
| `$\times$, $\approx$, $\pm$, $\rightarrow$` | “times”, “approximately”, “plus or minus”, “to” |
| `$e^{-\lambda t}$` | “e to the minus lambda t” |
| `ODNI`, `ICD`, `PHIA`, `arXiv:2402.18563` | “O D N I”, “I C D”, “P H I A”, “archive 2402.18563” |
| Bullets and numbered items | paragraph breaks, no bullets or numbers |

### The pre-upload gate

Before spending hours on a new script:

```bash
# must print nothing
grep -nE '\\[A-Za-z]+|\$|\||https?://|\*\*|__|^#' listening/<stem>/appendix.speech.txt
```

Also read the first and last paragraphs yourself. ElevenReader’s first generated audio is the only check that catches a misread name.

### Splitting long appendices

`--split` writes one file per `##` section; the Overdue Estimate becomes 12 files, with `08-annotated-bibliography.txt` the biggest. Upload all files first, then play the section you want. ElevenReader keeps them as library items; the numeric prefix preserves order. For a bibliography you want to drill by entry, ask pi to split Part G into per-entry scripts with the same converter.

### Pronunciation pass

The script has a small default lexicon (acronyms above; nothing invented for personal names). When a name or term is wrong:

```json
{
  "Gneiting": "GUY-ting",
  "Satopää": "SAH-toh-pah",
  "Qwen": "Chwen"
}
```

Save as `tools/listening-lexicon.json`, rerun with `--lexicon`. Change one entry at a time and test a 60-second section; do not guess phonetics for a name you have not heard pronounced. Keep the verified file in the repo so every future appendix gets the same treatment.

### Upload and player settings

1. Open [elevenreader.io](https://elevenreader.io/) (or the [iOS/Android app](https://elevenreader.io/)), sign in, tap **+**.
2. [**Upload a file**](https://elevenlabs.io/docs/help-center/product/mobile-apps/elevenreader/how-to-guides-for-elevenreader/how-do-i-add-content-to-elevenreader) → choose the `.txt`. ([Chrome extension](https://elevenlabs.io/docs/help-center/product/mobile-apps/elevenreader/how-to-guides-for-elevenreader/how-does-the-elevenreader-chrome-extension-work): click the icon on a web page to import; useful for arXiv abstracts and the written appendix on GitHub.)
3. Pick one narrator voice and keep it for the whole series. [1,000+ voices](https://elevenreader.io/) is a menu, not a decision to revisit weekly.
4. Speed: 1.0–1.25x for math and worked examples; 1.5–2x only for narrative or bibliography sweeps.
5. Bookmark before you pause; use the sleep timer for bedtime; [Ultra](https://elevenreader.io/pricing) users can [download a section for a walk](https://elevenlabs.io/docs/help-center/product/mobile-apps/elevenreader/how-to-guides-for-elevenreader/how-do-offline-downloads-work).
6. Never upload the same text again if you only want to re-listen — re-listening is free.

### Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| Reads “hash”, “asterisk”, “pipe”, “dollar” or a URL | Uploaded `.md` or missed math | Use the converter; run the `grep` gate; regenerate |
| Reads “backslash frac” or “lambda” as letters | LaTeX not converted (new command) | Add it to the script’s tables or ask pi to patch `tools/appendix_to_listening.py` and rerun |
| Upload rejected | Unsupported format, password, or [over 500 pages](https://elevenlabs.io/docs/help-center/product/mobile-apps/elevenreader/what-is-the-maximum-file-length-supported-in-elevenreader) | Export to `.txt`/`.docx`; remove password; split by section |
| Hours vanished fast | Listening at 2x+ or regenerating edited files | Check speed; edit the source once; keep the free 10 h at 1.0x for first passes |
| No audio file to download | [ElevenReader does not export audio](https://elevenreader.io/pricing) | Use [ElevenLabs web/API](https://elevenlabs.io/) if you need MP3s |
| Offline download expired | [60-day storage window](https://elevenlabs.io/docs/help-center/product/mobile-apps/elevenreader/how-to-guides-for-elevenreader/how-do-offline-downloads-work) | Renew before it expires; Ultra required |
| Scanned PDF reads strangely | No selectable text / OCR | Not an issue for generated appendices; use text export |

---

## 3. The listening loop

Audio is a view, not a home. Questions and corrections land in files, and the appendix gets better because of them.

| When | Move | Artifact |
|---|---|---|
| Before a walk or mats block | Convert the appendix; upload the section; hear the first 60 s | `listening/<stem>/…speech.txt` |
| During the listen | Bookmark; when a question hits, stop and dictate or type one line | `inbox/listen-questions.md` |
| Next desk block | Run `/explain-appendix` on the question; read the answer; if the appendix was wrong or thin, patch it and regenerate that section | `dreams/companions/<stem>/…`, fresh `.txt` |
| Weekly | Delete answered questions; prune any companion page that did not earn its keep | cleaner queue |

One rule keeps this honest: if a sentence took two listens to understand, it is a defect in the sentence, not in your ears. Fix the appendix, regenerate, move on.

---

## 4. The agentic explanation system: [herdr](https://herdr.dev/) + [pi](https://pi.dev/), DIY

The appendix is a library; the listener gets the tour; the agent is the librarian who can pull one book, work the sums, draw the diagram and check the citation. There is no app to build. It is the repo, pi sessions, herdr tabs and plain files.

### The four modes

| Mode | Prompt shape | Deliverable | Pass/fail gate |
|---|---|---|---|
| **Explain** | “Explain Paleka et al. (2025) and the four pitfalls in §8 Part G at three levels” | `dreams/companions/<stem>/<short>.md` | Cites the section; separates appendix / inference / unverified; ends with one dated drill |
| **Expand** | “Expand §7 into a one-page 2026 frontier brief with what changed and what to check” | one-page brief in the same companion folder | Claim, method, evidence, counter/limits, read-next, cost in pages/minutes |
| **Diagram** | “Draw the Bayesian update flow with the §2 numbers” | `.mmd` source + `.svg` + alt text under `companions/<stem>/diagrams/` | Every number traced to a section; SVG opens in the book |
| **Verify** | “Re-check every URL and arXiv ID in this appendix as of today” | `verification-YYYY-MM-DD.md` | Each link checked or marked failed/redirected; no silent edits |
| **Drill** | “Quiz me on §2 and §10; ten questions, answers, pass mark” | `drills/<short>.md` | Answers cite sections; 8/10 pass |

### The herdr side: one workspace, two more tabs

The `melon_cave` workspace already exists with the day tabs. Add two tabs only when you use them — layout first, agent second; `agent start` never creates a pane.

```bash
ws=$(herdr workspace list | jq -r '.result.workspaces[] | select(.label=="melon_cave") | .workspace_id')

# explain tab: one pi session per appendix, named
tab=$(herdr tab create --workspace "$ws" --label explain --no-focus)
pane=$(printf '%s\n' "$tab" | jq -r '.result.root_pane.pane_id')
herdr agent start explain-overdue --kind pi --pane "$pane"
herdr agent prompt explain-overdue \
  "Read dreams/2026-12-23-the-overdue-estimate-appendix.md. Summarize §7 and §8G for a listener, then stop." \
  --wait --timeout 120000
herdr agent read explain-overdue --source recent-unwrapped --lines 80
```

Use a second tab `listen` (a shell pane) for conversions and `--split`; a third tab `diagram` only if you keep diagrams open. The sidebar is the router; `blocked` is never approval — the pane that may edit, upload or publish is the pane with a human in it.

In the pi session, the project templates are already there:

```text
/explain-appendix dreams/2026-12-23-the-overdue-estimate-appendix.md Explain why Paleka et al. 2025 says accuracy is improper, and draw the four-pitfall map.
/listen-appendix dreams/2026-12-23-the-overdue-estimate-appendix.md --split
```

Project templates live in [`.pi/prompts/`](https://github.com/MelonCave/meloncave.github.io/tree/main/.pi/prompts) — [`explain-appendix.md`](https://github.com/MelonCave/meloncave.github.io/blob/main/.pi/prompts/explain-appendix.md) and [`listen-appendix.md`](https://github.com/MelonCave/meloncave.github.io/blob/main/.pi/prompts/listen-appendix.md) (load after project trust is granted; `/reload` after editing in a live session).

### Diagram rules for this machine

Checked 2026-12-24: `graphviz` (`dot`/`neato`), `mmdc` (Mermaid CLI) and `matplotlib` are **not** installed. Do not install a stack to draw three boxes.

| Need | Write | Where it renders | Rule |
|---|---|---|---|
| Flow, fault tree, causal loop, ACH matrix | **SVG** generated by pi with Python stdlib or hand-written, plus alt text | [mdBook](https://rust-lang.github.io/mdBook/), GitHub, browser, anywhere | Default for the book; every number labeled with its section |
| Quick web diagram | **[Mermaid](https://mermaid.js.org/)** fenced block (`.mmd` source kept) | GitHub renders it; the current mdBook build has no Mermaid renderer | Keep source and SVG side by side if it must appear in the book |
| Terminal sketch | ASCII/Unicode code block | terminal, mdBook, GitHub | Fastest; good for a 5-node sketch before a real diagram |

A diagram that has no numbers, labels or cited source is decoration. Reject it.

### Two worked prompts

**Explain one bibliography entry** ([Paleka et al. (2025) on arXiv](https://arxiv.org/abs/2506.00723); target: `dreams/companions/2026-12-23-the-overdue-estimate-appendix/paleka-2025-pitfalls.md`):

```text
/explain-appendix dreams/2026-12-23-the-overdue-estimate-appendix.md
Explain Paleka et al. (2025) "Pitfalls in evaluating language model forecasters" from §8 Part G.
Give: the one-sentence claim, the four pitfalls with a concrete example of each, what a forecaster must do differently on Monday, and one diagram spec. Fetch the arXiv abstract to check the title/authors; mark anything not in the appendix as fetched or inferred. Write the brief to dreams/companions/.../paleka-2025-pitfalls.md.
```

**Diagram the Bayes update with the appendix’s numbers** (target: `companions/<stem>/diagrams/bayes-update.svg`):

```text
Draw the Bayesian update in §2 as an SVG: prior 10% → prior odds 1/9 → likelihood ratio 3.5 → posterior odds 0.389 → posterior 28%. Label the log-odds step 1.25 nats. Put the SVG and a one-line alt text in dreams/companions/.../diagrams/, and cite §2 in every label. Do not install tools.
```

Then embed the companion into the book only when it earns a page — a companion is not automatically published (mdBook publishes what `src/SUMMARY.md` lists; `dreams/companions/` is not in the book).

### What to ask pi to build first

| Order | Artifact | Why first | Done when |
|---|---|---|---|
| 1 | Listen to The Overdue Estimate with `--split`; answer one question in a companion brief | proves the loop without new code | one brief cites § and one `.txt` was heard |
| 2 | One SVG diagram of the §2 Bayes flow | proves diagrams work without installations | SVG opens and numbers match §2 |
| 3 | Verify links in §7 and §8G | the appendix’s own promise is “checked on 2026-12-23” | dated note; any dead link fixed in source |
| 4 | A cross-appendix reading path: shared concepts (Bayes, calibration, source provenance) across the 33 appendices | turns the set into one library instead of 33 folders | a single index page in `src/` with links and pass/fail drills |
| 5 | Turn one companion brief into audio with the same converter | answers become listenable | answer `.txt` plays on the next walk |

---

## 5. What the appendix must contain to anticipate the agentic system

The 33 appendices are already close: numbered sections, lettered bibliography parts, one-sentence annotations, live links. Add only what makes both ElevenReader and pi reliable — no new build step, no fences.

| Element | Rule | Why |
|---|---|---|
| **Stable numbering** | Keep `## 1.` … and `### A.` …; never renumber an old section without noting it | pi and the listener refer to “§2” and “§8 Part G”; anchors that move break every answer |
| **Listening card** | One bold line under the title: `**Listen first:** §2 and §8; 12 min; the habit is one dated estimate a day.` | Tells the listener where the punchline is without reading 30 minutes first |
| **Notation table** | `| Symbol | Say | Meaning |` for every symbol in the file (σ, λ, ρ, $\bar o$, $R_\text{series}$) | The converter and pi both get one source for pronunciation and definition |
| **Bibliography schema** | One bullet per entry: `**Authors, *Title* (Year).** [link]. One or two sentences: claim, why it matters, what to check.` No nested bullets | Converts cleanly to speech; one entry = one agent task = one companion brief |
| **Agent companion block** | Last section: 5–10 questions to ask the agent, 3 diagram specs, 1 verification task with a date | The appendix states its own next drills instead of hoping the agent guesses |
| **Plain Markdown** | Inline `$…$` math, 3–4 column tables, link syntax not bare URLs, no raw HTML, no display-math blocks | The converter handles all of those; stray HTML and multi-line math are where speech breaks |
| **Links checked and dated** | Keep the “checked on YYYY-MM-DD” line and a short live-list section | Gives the verify agent a falsifiable starting date |
| **No baked audio** | Never commit `.txt`/`.mp3`/`.svg` outputs into the appendix; derived files live in `listening/` (gitignored) or `dreams/companions/<stem>/` | One home per item; source of truth stays Markdown + git |

A skeleton to paste at the end of a new appendix:

```markdown
## 12. Agent companion

**Ask the agent:**
1. Redo the worked example in §2 with <new numbers>; show every line.
2. Explain <key paper> in §8 Part X at three levels; what would change your mind?
3. Draw <mechanism> as an SVG with the numbers from §N.
4. Quiz me on §N: ten questions, answers, pass mark 8/10.

**Diagram specs:** <three one-line specs, each naming the section and the numbers>.

**Verify:** re-check every URL and arXiv ID as of YYYY-MM-DD; write `verification-YYYY-MM-DD.md`.
```

This convention is now in [src/dream-stories-template.md](dream-stories-template.md) for the next appendix.

---

## 6. First three blocks (if you want a dated start)

| Date | Block | Move | Done when |
|---|---|---|---|
| 2026-12-24 | 1 | Run the converter on The Overdue Estimate; upload `appendix.speech.txt`; listen to 60 s | No markup read; title and first numbers right |
| 2026-12-25 | 1 | Listen §1–§2 on a walk; log one question in `inbox/listen-questions.md` | One dated question on disk |
| 2026-12-26 | 1 | `/explain-appendix` answers it; write companion brief; if the appendix was thin, patch and regenerate | Brief cites § and ends with a dated test |

Sabbath is Sabbath. Do not build the whole system in one sitting; build the loop once and let the next 32 appendices ride it.

---

## 7. Limits and open questions

- **What was run:** converter tested on all 33 `dreams/*-appendix.md` files on 2026-12-24; zero residual checks; word/character/hour/cost numbers above measured from those outputs. [mdBook](https://rust-lang.github.io/mdBook/), [herdr](https://herdr.dev/), [pi](https://pi.dev/), Python 3.14 present; `dot`, `mmdc`, `matplotlib` absent.
- **What was read:** [ElevenReader help-center pages](https://elevenlabs.io/docs/help-center/product/mobile-apps/elevenreader) and [pricing](https://elevenreader.io/pricing), [ElevenLabs API pricing](https://elevenlabs.io/pricing/api), all read 2026-12-24. Prices, limits and voice catalogs change; re-check before buying or quoting a number.
- **Open:** whether the web uploader accepts `.md` directly ([marketing page](https://elevenreader.io/) says Markdown, [help center](https://elevenlabs.io/docs/help-center/product/mobile-apps/elevenreader/how-to-guides-for-elevenreader/how-do-i-add-content-to-elevenreader) lists five formats) — use `.txt` and don’t depend on it. Whether a per-document pronunciation lexicon appears in ElevenReader — none documented; our lexicon lives in the [converter](https://github.com/MelonCave/meloncave.github.io/blob/main/tools/appendix_to_listening.py).
- **The library is written:** the 33 appendices are source-of-truth Markdown; audio and companion briefs are derived. If an agent learns something that belongs in the appendix, patch the appendix and regenerate; do not leave the lesson in a chat log.

**Sources (read 2026-12-24):**

- ElevenReader — what it is: <https://elevenlabs.io/docs/help-center/product/mobile-apps/elevenreader/what-is-elevenreader>
- How do I add content: <https://elevenlabs.io/docs/help-center/product/mobile-apps/elevenreader/how-to-guides-for-elevenreader/how-do-i-add-content-to-elevenreader>
- Maximum file length (500 pages): <https://elevenlabs.io/docs/help-center/product/mobile-apps/elevenreader/what-is-the-maximum-file-length-supported-in-elevenreader>
- How hours work: <https://elevenlabs.io/docs/help-center/product/mobile-apps/elevenreader/how-to-guides-for-elevenreader/how-do-elevenreader-hours-work>
- Offline downloads: <https://elevenlabs.io/docs/help-center/product/mobile-apps/elevenreader/how-to-guides-for-elevenreader/how-do-offline-downloads-work>
- ElevenReader pricing / FAQ: <https://elevenreader.io/pricing>
- ElevenLabs API pricing: <https://elevenlabs.io/pricing/api>
- Herdr navigation notes in this repo: [`src/navigation-strategies.md`](navigation-strategies.md)
- Existing template: [`src/dream-stories-template.md`](dream-stories-template.md)

*Back to [the template](dream-stories-template.md) · [Melon Cave README](https://github.com/MelonCave/meloncave.github.io/blob/main/README.md).*
