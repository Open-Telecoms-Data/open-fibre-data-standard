# AGENTS.md

This file provides guidance to AI coding agents when working with code in this repository.

## What this repository is

The Open Fibre Data Standard (OFDS): a JSON Schema for describing fibre optic networks, its codelists, worked examples in several publication formats, and the Sphinx documentation published at standard.ofds.info. Developer information about the standard (style guides, schema conventions, changelog style) lives in the [OFDS development handbook](https://ofds-standard-development-handbook.readthedocs.io/en/latest/), not in this repository.

## Commands

Install with `pip install -r requirements.txt` (pinned; edit `requirements.in` and recompile with pip-tools to change dependencies). `python manage.py pre-commit` also needs `mermerd` on `PATH`, and calls the `libcoveofds` and `mdformat` CLIs.

CI runs these from the repository root, and each must pass (`.github/workflows/precommit.yml`, `mdformat.yml`, `linkcheck.yml` and `run-tests.yml`):

```bash
python manage.py pre-commit && git diff --exit-code   # regenerate derived files; CI fails if anything changes
mdformat --check docs                                  # Markdown formatting
cd docs && make dirhtml                                # build the docs (CI also runs `make linkcheck`)
pytest tests                                           # tests
```

After any change, run all four and report the results. After `pre-commit`, check `git diff` for changes to files you didn't expect, and commit what it regenerates along with the change. If a check fails, fix the cause or report the failure; don't treat the change as done.

- Run one test: `pytest tests/test_csv.py::test_name` (or `-k pattern`).
- Live-reloading docs on http://127.0.0.1:8000/: `cd docs && make autobuild`.
- Refresh codelists from upstream sources: `python manage.py update-codelists` (`update-country FILE` is separate). Run `python manage.py --help` for the other commands.

## Architecture

### Single source of truth, many derived files

Almost everything flows from two hand-written files:

- `schema/data_formats/json/network-schema.json`: the schema. Entities are `$defs` marked `"x-logical-type": "entity"`; `"attribute"` and `"exclude"` mark other defs. Foreign keys between entities are expressed with `x-references`, and `x-relationship-label` names relationships in diagrams.
- `examples/json/network-package.json`: the canonical example.

`python manage.py pre-commit` regenerates from those:

- `schema/data_formats/json/network-schema.csv` (via `ocdskit` `mapping_sheet`)
- `schema/data_model/` (entity CSVs and `data_model.mmd`, via `update_data_model_docs()`)
- `schema/data_formats/geopackage/network-schema.gpkg` (via `schema/data_formats/geopackage/buildofdsgeopackage.py`), then `examples/geopackage/network.gpkg` (via `populate_gpkg.py`)
- `docs/reference/data_formats/geopackage/geopackage.mmd` (via `mermerd`, then post-processed in `manage.py`)
- `examples/csv/` and `examples/csv/template/` (via `flattentool`; non-CSV files such as `README.md` are kept)
- `docs/reference/data_formats/csv.md` (via `update_csv_docs()`)
- `examples/geojson/nodes.geojson` and `spans.geojson` (via `libcoveofds jsontogeojson`)
- then `mdformat docs`

Never edit derived files by hand: change the schema, the example or the generator code, rerun `pre-commit`, and commit the regenerated files with the change. `tests/test_derived_files.py` also checks that `schema/data_model/` is up to date. When reviewing, flag any change that would leave derived files out of step with their source.

Other examples in `examples/json/` and `examples/geojson/` (e.g. `api-response.json`, `network-embedded.json`, `multiple-networks.geojson`) are hand-maintained and must be updated manually when the schema changes; `pull_request_template.md` lists them.

### Schema walkers in `manage.py`

Several functions walk the schema:

- `extract_model()`: walks entities recursively, collecting attributes and relationships (including every `x-references` with the path to the referencing property). Feeds `schema/data_model/`.
- `generate_csv_reference_markdown()`: walks the dereferenced (`jsonref`) schema table by table for the CSV docs.
- `get_csv_references()`: maps `extract_model()` relationships to CSV tables and columns.
- `buildofdsgeopackage.Builder`: its own walk that turns the schema into GeoPackage tables and relation tables.

Before proposing or writing a new function in `manage.py` or `docs/conf.py`, search both files for existing logic that already does the job, and say in the plan what you found and why you are or aren't reusing it. This matters most for anything that walks `network-schema.json`. If an existing walker is almost right, extend it (for example, by recording more data in what it returns) rather than writing a parallel walk. Only write a new walk if extending would distort what the existing function is for, and say why in the plan.

### Documentation (`docs/`)

Sphinx with MyST Markdown, built as `dirhtml`. Reference pages render the schema with the `jsonschema`, `jsoninclude` and `csv-table` directives (from `sphinxcontrib-opendataservices` and related extensions), reading files relative to `docs/`. `docs/conf.py`'s `env-before-read-docs` hook copies the schema, package schema, codelists and GeoPackage template into the build output, replaces `{{version}}` placeholders with the Read the Docs version (or the local autobuild URL when building locally), and exports GeoPackage table definitions to CSV. The changelog is `docs/history/changelog.md`. `docs/locale/` holds translation catalogs.

### Tests (`tests/`)

- `test_json.py`: repository-wide JSON/CSV hygiene and schema conventions using `jscc` (walks the repo, skipping the directories in `tests/__init__.py`'s `EXCLUDED`).
- `test_examples_json.py`: validates the JSON examples against the schema with `libcoveofds`.
- `test_csv.py`, `test_codelists_docs.py`, `test_data_model_docs.py`: check generated CSVs, codelists and their docs stay consistent with the schema.
