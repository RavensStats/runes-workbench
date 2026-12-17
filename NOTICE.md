# Third-party notices

The code in this repository is MIT licensed (see [LICENSE](LICENSE)). The following material keeps
its own licence:

- **Linear A data inherited from the original project.** `backend/app/static/ht13.webp`, the
  tutorial videos in `frontend/public/tutorials/`, and the derived scores in `benchmark/history/`
  come from or show SigLA drawings and transcriptions (Salgarella & Castellan, via lineara.eu,
  M. Navarre), licensed **CC BY-NC-SA 4.0**. They are kept only until the rune equivalents
  replace them, and must not be used commercially.
- **Ultralytics** (the YOLO detector library, a dependency in `requirements.txt`) is licensed
  **AGPL-3.0**. Running this app with it as a network service means the combined program's
  source must be offered to its users; this repository being public satisfies that. The stock
  pretrained weights `yolo26n.pt` at the repository root are Ultralytics' own, also AGPL-3.0,
  redistributed unchanged; the app falls back to them when no trained model is installed.
- **MySQL Connector/Python** (`mysql-connector-python`, the backend's database driver) is
  licensed **GPL-2.0 with Oracle's Universal FOSS Exception**, which allows its use, unchanged,
  by programs under an OSI-approved licence such as MIT.
- `scripts/licence_check.py` fails CI if a new runtime dependency is GPL, AGPL or
  non-commercial; the packages above are its allowlist.
- **Rune data** will be listed with its source, licence and credit in `DATA_SOURCES.md` as it is
  added. Nothing is added whose licence is unclear.
