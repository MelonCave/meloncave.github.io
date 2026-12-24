---
description: Turn an appendix into a checked ElevenReader speech script
argument-hint: "<appendix.md> [--split]"
---
Turn ${1} into a listening script for ElevenReader.

1. Run `python3 tools/appendix_to_listening.py ${1} ${@:2}` and read the generated script (or `--stdout`) end to end.
2. Check the title, section headings, numbers, symbols, names and the last line by ear on paper: list any likely misreads. Offer `--lexicon` JSON entries only where you know a better spoken form; do not edit the source appendix.
3. If the appendix is long or the listener wants to jump by section, run with `--split` and report each file with its estimated minutes.
4. Report: output path, word count, estimated minutes at 150 wpm, residual-check count, and the exact upload steps. Do not upload anything — uploading is the human's step.
