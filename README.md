# gor-toolkit-indexical

**Geometry of Reporting XI (2025-119)** — Indexical Bridging Toolkit.

This repository implements the *indexical-bridge* module proposed in the preprint
**“報告の幾何学XI：型差の橋渡し── indexicalの非可換性とコンテキスト束縛 (2025-119)”**.

## What’s inside

- `src/indexical_bridge/` – Core library (β, δ, π, μ, L_U, χ, Preflight, CLI)
- `examples/` – Three MWE YAML inputs (meeting / labnote / dialogue)
- `tests/` – Minimal test skeletons
- `docs/` – LaTeX sources (main text + Appendix A)

## Install

```bash
python -m venv .venv && source .venv/bin/activate
pip install -U pip
# library does not require external deps beyond stdlib; numpy optional for bootstrap
```

## CLI

```bash
python -m indexical_bridge.cli --input examples/mwe_meeting.yaml --ops "B,E" --preflight strict
```

## API (minimal signatures)

```python
bind_deixis(text: str, CL: dict) -> tuple[str, list]
shift_modality(text: str, CL: dict) -> str
lift_viewpoint(reports: list[str], CLs: list[dict]) -> str
normalize_preserving(text: str) -> tuple[str, dict]

compute_L_U(report_original: str, report_transformed: str) -> float
preflight_check(report: str, CL: dict, verbose: bool = True) -> dict
compute_chi(report: str, CL: dict, E_func, B_func, n_bootstrap: int = 1000, random_seed: int | None = None) -> dict
```

## License

- Code: MIT
- Texts (LaTeX / README / YAML): CC BY 4.0

## Citation

See `CITATION.cff`.


---

## Quick start (dev)

```bash
# 1) Create venv
python -m venv .venv && source .venv/bin/activate

# 2) Install in editable mode
pip install -U pip
pip install -e .
pytest -q   # optional: run tests

# 3) Run CLI (examples)
python -m indexical_bridge.cli --input examples/mwe_meeting.yaml --ops "B,E" --preflight strict
```

> If `python -m indexical_bridge.cli` fails, ensure your shell is inside the project root
> and the venv is activated (so the package is importable).
