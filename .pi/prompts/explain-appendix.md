---
description: Explain, expand or diagram one section or bibliography entry of a Melon Cave appendix
argument-hint: "<appendix.md> <question-or-task>"
---
Appendix: ${1}
Task: ${@:2}

Read the appendix in full before answering. Ground every claim in the appendix or in a source you actually fetched with web_fetch or read from a local file. Never invent a number, citation, Scripture reference or claim. Separate what the appendix says, what you infer, and what is unverified.

Do the requested task:

- **Explain** — one-sentence answer; three short levels (smart 15-year-old, practitioner, exam-ready with the appendix's own numbers/notation); where it sits (section or bibliography part); one common mistake; one dated drill with a pass/fail test.
- **Expand** — a one-page brief for the entry or section: claim, method, evidence, counter-evidence or limitations, what to read next from the bibliography, and the cost in pages/minutes to read the source. Write it to `dreams/companions/<appendix-stem>/<short-name>.md`.
- **Diagram** — write both a Mermaid source (`.mmd`) and a standalone SVG (`.svg`) plus one line of alt text into `dreams/companions/<appendix-stem>/diagrams/`. Use pure Python 3 stdlib or hand-written SVG; do not install tools. Label every edge/number with its source section. Remember GitHub renders Mermaid, the current mdBook build does not — embed SVG for the book.
- **Drill or quiz** — 10 questions with answers and the supporting section for each; state the pass mark.

Rules:
- One home for the answer: write the deliverable to disk under `dreams/companions/<appendix-stem>/` and report the path. Do not edit the source appendix unless the task explicitly says to.
- Keep the appendix's bluntness and exact numbers; do not soften or add both-sides hedging.
- Do not upload to ElevenReader, publish, or buy anything.

End with: what exists on disk now, and one dated next action with a pass/fail test.
