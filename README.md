# Runes Workbench

> **Archived.** Rune support now lives in
> [RavensStats/lineara-workbench](https://github.com/RavensStats/lineara-workbench): set
> `SCRIPT=younger_futhark` (or `elder_futhark`, `medieval_runes`). The rune inventories are in
> `backend/app/inventories/` and the feasibility kit is in `research/runes/` there. This
> repository is kept read-only for its history.

A web workbench for reading and editing runic inscriptions: upload a photo, let the model box and
name each rune, correct the boxes, and build a shared, citable edition with colleagues.

**Status: early.** This repository starts from the Linear A workbench built by ASE Group 3 (see
[CREDITS.md](CREDITS.md)). It still reads Linear A out of the box. The adaptation to runes is
under way:

1. A feasibility test: can the reader find and name runes on photos of carved stone?
2. The script as a data file (Elder Futhark, Younger Futhark or medieval runes, chosen with
   `SCRIPT=`), a pluggable data-source adapter, and neutral wording in the interface.
3. A first rune reader on openly licensed data and font renders, replaced by a runologist's
   curated data when it arrives.

## What carries over

- a two-stage reader (a detector, then a classifier with a nearest-neighbour vote and a sign
  comparer), with a benchmark harness and a fixed train/validation/test split per object;
- a box editor with history, comments and sharing;
- editions: compare, merge, releases, votes, citation and export;
- discussions, mentions, notifications and work queues.

## Run it

The setup, data, training, benchmark and test instructions are those of the original project:
[docs/ORIGINAL_README.md](docs/ORIGINAL_README.md), from "1. Requirements".

## Licence

The code is MIT ([LICENSE](LICENSE)). Some inherited data and dependencies have their own
licences, listed in [NOTICE.md](NOTICE.md).
