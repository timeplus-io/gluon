# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

Timeplus Python SDK (`timeplus` on PyPI). Setup, test variables, regeneration and release steps are in @CONTRIBUTING.md.

## Generated code

- `src/swagger_client/`, `tests/generated/` and `docs/` are generated from `spec/swagger.yaml` by `make gen`. Never edit them by hand.
- To change the generated client, add a patch to `scripts/patch_generated.py` and run it. `python3 scripts/patch_generated.py --check` verifies the patches are applied.
- `src/swagger_client/timeplus/` (generated API classes) is not the SDK. The SDK is `src/timeplus/`.

## Tests

- Most tests in `tests/` create real streams and need a live Timeplus server plus the `TIMEPLUS_*` environment variables. Without them they fail; that is not a code problem.
- These need no server: `pytest tests/test_no_server.py tests/test_generated_patches.py`
- Cover a bug fix with a mocked test in `tests/test_no_server.py` where possible.
- Rows read from a multi-shard stream have no fixed order. Assert that rows are present, not where they are.
- A test that hits an endpoint the server does not serve raises `EndpointNotFoundError` and is skipped by `tests/conftest.py`.

## Design practice

Running queries is the SDK's main job. Do not add wrapper classes for SQL-backed objects (streams, views, external streams, ...); only wrap resources with no SQL behind them, such as dashboards or apps. Existing wrappers stay as they are.

## Git

- Branch from `develop` as `feature/<description>`; open PRs against `develop` (squash-merged).
- `src/timeplus/version.py` is written by `make build` from the latest git tag. Do not commit local changes to it.
- `make lint` fails only on syntax errors and undefined names; `make format` runs black on `src/timeplus` only.
