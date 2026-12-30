[Condensearr](../README.md) / [Guides](README.md) / Development and licensing

# Development and licensing

- [Testing](#testing)
- [Docs](#docs)
- [License](#license)
- [Security scanning](#security-scanning)

## Testing

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt pytesseract opencv-python pytest
.venv/bin/pytest tests/ -v
```

Or without pytest: `python3 -m unittest discover -s tests -v`

Tests include: CLI help and imports, optional deps, `compute_cut_quality_stats`, and the **method matrix** (matrix JSON structure and a one-combo smoke run with `run_matrix.py --gen-fixture --limit 1`).

## Docs

- **[docs/DESIGN.md](../docs/DESIGN.md)** — Design and signal logic (motion, audio, OCR, fusion, validation).
- **[docs/VLM.md](../docs/VLM.md)** — Optional VLM (calibrator + appeals court), CPU/GPU, backends.
- **[docs/METHOD_MATRIX.md](../docs/METHOD_MATRIX.md)** — Method matrix: how to run, interpret, and what the results mean.
- **[docs/METHOD_MATRIX_RESULTS.md](../docs/METHOD_MATRIX_RESULTS.md)** — NBA clip reference results table.
- **[docs/ARR_INTEGRATION.md](../docs/ARR_INTEGRATION.md)** — Tdarr and *Arr integration.
- **[docs/LEGAL.md](../docs/LEGAL.md)** — Legal: MIT, dependency compatibility, sharp corners.

## License

**MIT License.** Copyright (c) 2025 snapetech. See [LICENSE](../LICENSE) for full terms.

## Security scanning

Run scripts/security-scan-local.sh for local Semgrep Community Edition and applicable Trivy scans. Public GitHub Actions workflows run these scans on changes and weekly, alongside any existing CodeQL workflow. See [the scanning guide](../docs/security-scanning.md) for offline setup and updates. Run scripts/install-security-hooks.sh once to enable the staged Semgrep pre-commit hook.

### Watch a condensed replay without seeing the result first

Run `python3 condensearr.py recording.mp4 --spoiler-free --target-minutes 20 --lead-in 3 --out-dir replays`. The target is approximate. Additional lead-in can lengthen the cut. Each run creates a neutral MP4 name, removes original chapters and metadata, and saves a matching *.replay.json timing map for IPTV Tunerr's DVR replay tab. Select the cut, map and original there to switch to the full recording at the current play.

Keep the original unchanged alongside the cut. Scores visible or audible during the game remain in the recording. Disable automatic thumbnails on third-party library servers.

[All guides](README.md) · [Back to Condensearr](../README.md)
