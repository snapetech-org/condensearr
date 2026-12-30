# Condensearr

<p align="center">
  <a href="https://github.com/snapetech-org/condensearr/actions/workflows/publish-container.yml"><img src="https://github.com/snapetech-org/condensearr/actions/workflows/publish-container.yml/badge.svg" alt="Container build status"></a>
  <a href="https://github.com/snapetech-org/condensearr/releases/latest"><img src="https://img.shields.io/github/v/release/snapetech-org/condensearr?sort=date&amp;label=version&amp;color=007ec6" alt="Latest release"></a>
  <a href="#docker"><img src="https://img.shields.io/badge/docker-condensearr-007ec6?logo=docker&amp;logoColor=white" alt="docker condensearr"></a>
  <br>
  <a href="#install"><img src="https://img.shields.io/badge/CLI-install-4269a5" alt="CLI install"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-de5a32" alt="license MIT"></a>
  <a href="https://github.com/snapetech-org/condensearr/issues"><img src="https://img.shields.io/badge/support-issues-5865F2?logo=github&amp;logoColor=white" alt="support issues"></a>
</p>

**Condensearr** turns long sports (and similar) recordings into shorter condensed cuts by keeping high-action segments and dropping low-action stretches. It fuses video motion, audio (loudness, onsets, whistle-like peaks), and optional scorebug OCR into one cutlist and encodes a single output file.

- **Local only** — processes files you already have; no streaming, no DRM bypass.
- **CLI-first** — scriptable, non-interactive, exit codes for automation.
- **Validation** — optional checks that the encode matches the EDL and that kept segments are higher-action than cut regions.

[Requirements](#requirements) · [Install](#install) · [Docker](#docker) · [Quick start](#quick-start) · [Options](guides/detection-and-validation.md#options-summary) · [Validation](guides/detection-and-validation.md#validation) · [All guides](guides/README.md)

## Make a first cut

Work on a copy of a short recording that contains a quiet stretch and a known highlight. Start with motion and audio. Review the cut around the highlight before adding scoreboard OCR or an optional vision model.

| Goal | Method |
| --- | --- |
| Pick a detector | Compare the [method matrix](docs/METHOD_MATRIX.md) with [measured results](docs/METHOD_MATRIX_RESULTS.md). |
| Check an edit | Use [validation](guides/detection-and-validation.md#validation) to compare the encode with the edit list and inspect the dropped sections. |
| Locate a scoreboard | Review [the optional VLM setup](docs/VLM.md) and check the selected region on a sample frame. |
| Automate a library | Run a small test through the [Tdarr and Arr integration](docs/ARR_INTEGRATION.md) before enabling a queue. |

Keep the original recording until you have watched the result. High motion or loud audio can be a crowd shot, and a decisive moment can happen in silence.

## Requirements

- **ffmpeg** and **ffprobe** on `PATH`
- **Python 3.9+**
- **numpy** (required)
- Optional: **pytesseract** + system **tesseract-ocr** (for clock OCR)
- Optional: **opencv-python** (for auto scorebug detection and VLM ROI candidates)
- Optional: **llama-cpp-python** + **huggingface-hub** (for VLM clock ROI calibrator)

## Install

```bash
pip install numpy
# Optional for OCR / auto-ROI:
pip install pytesseract opencv-python
# Optional for VLM (clock ROI calibrator on real sports footage):
pip install opencv-python llama-cpp-python huggingface-hub
```

## Docker

The published image includes Python, NumPy, ffmpeg, and ffprobe. Mount input read-only and an output directory read-write; pass your host UID/GID so generated files belong to you:

```bash
mkdir -p output
docker run --rm --user "$(id -u):$(id -g)" \
  -v "$PWD:/input:ro" -v "$PWD/output:/output" \
  ghcr.io/snapetech-org/condensearr:latest \
  /input/recording.mkv --config /opt/condensearr/condensearr_config.full.json \
  --out /output/recording.condensed.mkv
```

For OCR and automatic scorebug detection, build with `--build-arg WITH_OCR=1`; this adds Tesseract, pytesseract, and headless OpenCV. VLM dependencies are not included in the published image.

## Quick start

```bash
# Minimal: output next to input as <stem>.condensed.mkv
python3 condensearr.py /path/to/recording.mkv

# Recommended: full config + diagnostics (default = variable-length; add --target-minutes 18 for fixed length)
python3 condensearr.py /path/to/recording.mkv \
  --config condensearr_config.full.json \
  --out condensed.mkv \
  --emit-diagnostics diagnostics.json

# Validate after encode
python3 validate_condensed.py --output condensed.mkv --diagnostics diagnostics.json
```

For production runs, use **fused** mode (default) with the full config so motion, audio, and optional clock OCR are all used. See [Best way to run](guides/detection-and-validation.md#best-way-to-run) below. **Default:** variable-length — we remove the most obviously removable (low-action) content. **Optional:** pass `--target-minutes N` to condense to a fixed length (e.g. 18 min). See [docs/DESIGN.md](docs/DESIGN.md#condensing-model).

## Guides

<a id="all-optional--advanced-features"></a><a id="automation-tdarr--arr"></a><a id="best-way-to-run"></a><a id="method-matrix"></a><a id="optional-vlm-as-clock-roi-calibrator"></a><a id="options-summary"></a><a id="run-with-vlm"></a><a id="validation"></a><a id="vlm-config"></a><a id="vlm-install"></a>

**[Detection and validation](guides/detection-and-validation.md)**

<a id="docs"></a><a id="license"></a><a id="security-scanning"></a><a id="testing"></a><a id="watch-a-condensed-replay-without-seeing-the-result-first"></a>

**[Development and licensing](guides/development-and-licensing.md)**

[Releases](https://github.com/snapetech-org/condensearr/releases) · [Attribution](NOTICE) · [License](LICENSE) · [Issues](https://github.com/snapetech-org/condensearr/issues)
