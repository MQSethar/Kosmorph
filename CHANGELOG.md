# Changelog

All notable changes to **Kosmorph** are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.3.0] - 2026-11-29

### Added
- Centralized XDG/Windows platform path resolution in `kosmorph/core/paths.py` (`app_data_dir`, `app_config_dir`, `plugins_dir`, `ensure_dir`) with `$KOSMORPH_HOME` override.
- `tests/conftest.py` with automatic `$KOSMORPH_HOME` test isolation and expanded core tests in `tests/test_core.py`.
- GitHub Actions CI pipeline (`.github/workflows/ci.yml`) running `pytest`, `ruff`, and `mypy` across Linux, Windows, and macOS (Python 3.10–3.13).
- Pre-commit configuration (`.pre-commit-config.yaml`) and `[tool.ruff]`, `[tool.mypy]`, and `[tool.pytest.ini_options]` settings in `pyproject.toml`.

### Changed
- Completed full rebrand to **Kosmorph** across `pyproject.toml`, `kosmorph/`, CLI, Tkinter GUI (`KosmorphApp`), Linux `.desktop` entry (`packaging/linux/kosmorph.desktop`), Arch `PKGBUILD`, and `README.md`.
- Fully integrated the adapted organizer, ignore, TOML config, watcher, duplicate detection, and empty-directory modules as native Kosmorph components (`.kosmorphignore`, `[kosmorph]` TOML config, `.kosmorph_` atomic temp files), while retaining MIT third-party attribution.
- Simplified `.github/workflows/release.yml` to build standard Python sdist and wheel packages until Phase 4 native packaging is added.

### Removed
- Legacy `kosmos` script alias, hardcoded `~/.kosmos` directory references, `.kosmosignore` / `.foldrignore` legacy fallbacks, and redundant `requirements.txt`.

## [0.2.0] - 2026-11-23

### Added
- Initial Kosmorph beta with 20 registered actions, Tkinter desktop GUI, CLI subcommands, and modular backend architecture.
