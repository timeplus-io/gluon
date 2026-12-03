# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

Timeplus Python SDK (`timeplus` on PyPI). Setup, test variables, regeneration and release steps are in @CONTRIBUTING.md.

## Generated code

- `src/swagger_client/`, `tests/generated/` and `docs/` are generated from `spec/swagger.yaml` by `make gen`. Never edit them by hand.
- To change the generated client, add a patch to `scripts/patch_generated.py` and run it. `python3 scripts/patch_generated.py --check` verifies the patches are applied.
- `src/swagger_client/timeplus/` (generated API classes) is not the SDK. The SDK is `src/timeplus/`.

## Tests

- `tests/unit/` needs no server and no network (the REST client is mocked; opening a socket fails the test). Run with `make test`. Every change to `src/timeplus/` gets a unit test here.
- `tests/functional/` runs against a live Timeplus. `make test-docker` starts Timeplus Enterprise in Docker, runs them and removes the container; `make test-functional` uses an existing server via `TIMEPLUS_HOST` and skips without it.
- Fixtures are shared through `conftest.py`, as fixtures; test files cannot import each other (pytest runs in importlib mode).
- Rows read from a multi-shard stream have no fixed order. Assert that rows are present, not where they are.
- A test that hits an endpoint the server does not serve raises `EndpointNotFoundError` and is skipped by `tests/functional/conftest.py`.

## Design practice

Running queries is the SDK's main job. Do not add wrapper classes for SQL-backed objects (streams, views, external streams, ...); only wrap resources with no SQL behind them, such as dashboards or apps. Existing wrappers stay as they are.

## Git

- Branch from `develop` as `feature/<description>`; open PRs against `develop` (squash-merged).
- `src/timeplus/version.py` is written by `make build` from the latest git tag. Do not commit local changes to it.
- `make lint` fails only on syntax errors and undefined names; `make format` runs black on `src/timeplus` only.
