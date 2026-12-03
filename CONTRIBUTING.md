# Contributing

## Layout

```
src/timeplus/         hand-written SDK (REST resource wrappers, DB API, SQLAlchemy dialect)
src/swagger_client/   REST client generated from spec/swagger.yaml -- do not edit by hand
tests/unit/           unit tests: no server, no network (the REST client is mocked)
tests/functional/     functional tests: run against a deployed Timeplus
tests/generated/      test stubs from the generator; kept, not run
docs/                 generated API reference
scripts/              patch_generated.py: re-applies the SDK's patches to the generated client
                      functional_test_docker.sh: runs the functional tests against Docker
spec/swagger.yaml     Timeplus REST API spec the client is generated from
examples/             sample code
```

The wheel ships two top-level packages, `timeplus` and `swagger_client`.
Note that `src/swagger_client/timeplus/` (generated API classes) is not the
same thing as `src/timeplus/` (the SDK).

## What to wrap

Running queries is the SDK's most important function. Objects that are backed
by SQL (streams, views, materialized views, external streams, and so on) can
be created and managed by running SQL, so do not add new wrapper classes for
them. Only add a wrapper for a resource that has no SQL behind it, such as
dashboards or apps.

The existing wrappers stay as they are; this is the practice for new work.

## Setup

```bash
make venv && source .venv/bin/activate
make init        # pip install -e ".[dev]"
```

## Lint and format

```bash
make lint        # flake8 on src/timeplus; only syntax errors and undefined names fail
make format      # black on src/timeplus
```

The generated client is neither linted nor formatted.

## Tests

There are two suites.

**Unit tests** (`tests/unit/`) have no external dependency. The generated REST
client, or urllib3 underneath it, is mocked, and a fixture fails any test that
tries to open a socket. Every change to `src/timeplus/` should come with one.

```bash
make test                                   # unit tests (same as make test-unit)
pytest tests/unit/test_dbapi.py -k <name>   # one test
```

**Functional tests** (`tests/functional/`) create and delete real streams on a
running Timeplus. The simplest way to run them needs only Docker:

```bash
make test-docker                            # start Timeplus Enterprise (latest) in Docker, test, remove it
TIMEPLUS_VERSION=3.5.1-rc.2 make test-docker
scripts/functional_test_docker.sh -k view   # extra arguments go to pytest
```

To run them against a server you already have, set these variables; without
`TIMEPLUS_HOST` the tests are skipped:

| Variable | Meaning |
|----------|---------|
| `TIMEPLUS_HOST` | server URL, including the scheme |
| `TIMEPLUS_WORKSPACE` | workspace id |
| `TIMEPLUS_API_KEY` | API key; or use `TIMEPLUS_USERNAME` and `TIMEPLUS_PASSWORD` |
| `TIMEPLUS_REPLICATION_NUMBER` | replication factor for test streams (default 1; CI uses 3) |

```bash
make test-functional                        # functional tests, against TIMEPLUS_HOST
make test-all                               # unit + functional against TIMEPLUS_HOST
```

A functional test that calls an endpoint the server does not serve is skipped,
not failed. Rows read back from a multi-shard stream have no fixed order, so
assert that rows are present, not where they are.

CI runs the unit tests on every push and pull request, then `make test-docker`
as a separate job. The image tag comes from the `TIMEPLUS_VERSION` repository
secret (Settings > Secrets and variables > Actions); if it is not set, the
`latest` tag is used.

Files matching `env*.sh` are gitignored; keep your local settings there.

## Updating the REST API

1. Replace `spec/swagger.yaml` with the latest neutron API spec.
2. Run `make gen`. This needs the `swagger-codegen` (v2) CLI. It regenerates
   `src/swagger_client/`, `tests/generated/` and `docs/`, then runs
   `scripts/patch_generated.py`.
3. Run `make test` and `make test-functional`, then `make format`.

### Patches to the generated client

The SDK depends on a few changes to the generator's output. They live in
`scripts/patch_generated.py`, which `make gen` runs automatically:

- **Streaming queries**: `v1beta2_queries_post` defaults `_preload_content` to
  `False`, so `timeplus.Query` can stream results from the raw response.
- **String bodies**: `rest.py` sends a `str` body as-is instead of JSON-encoding
  it again.
- **Username/password auth**: `api_client.py` sends an HTTP Basic
  `Authorization` header, and its `__del__` no longer raises at interpreter exit.
- **Fields the server omits**: the setters for alert `trigger_query` and
  `resolve_query`, query result `header`, and several view fields
  (`materialized`, `target_stream`, `ttl`, ...) accept `None`.
- **Stream mode**: an empty `mode` is accepted.

To change the generated client, add a patch to that script; never edit
`src/swagger_client/` directly.

If the generator's output changes so that a patch no longer applies, the
script fails with an error naming the patch; update the script rather than
editing the generated file. `tests/unit/test_generated_patches.py` fails if the
client is ever committed without the patches.

## Release

Publishing a GitHub release publishes the package to PyPI. The package
version is the release tag without its leading `v`.

1. Create a release on GitHub with a new tag such as `v2.0.0` (or `v2.0.0b5`
   for a pre-release), targeting `develop`.
2. The "Publish to PyPI" workflow (`.github/workflows/publish.yml`) runs the
   unit tests, builds the sdist and wheel with that version, and uploads them
   to https://pypi.org/project/timeplus/.

A version can be uploaded to PyPI only once. If a release went out wrong,
publish a new version; do not re-use the tag.

The workflow uses PyPI trusted publishing, so there is no API token. PyPI
must list this as a trusted publisher of the `timeplus` project (PyPI >
project `timeplus` > Manage > Publishing): owner `timeplus-io`, repository
`gluon`, workflow `publish.yml`, environment `pypi`.

To build locally, or upload by hand in an emergency:

```bash
make build       # writes src/timeplus/version.py from the latest tag, builds sdist and wheel
make upload      # twine upload, using ./.pypirc (gitignored)
```
