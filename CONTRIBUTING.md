# Contributing

## Layout

```
src/timeplus/         hand-written SDK (REST resource wrappers, DB API, SQLAlchemy dialect)
src/swagger_client/   REST client generated from spec/swagger.yaml -- do not edit by hand
tests/                integration tests (need a Timeplus server)
tests/generated/      test stubs from the generator; kept, not run
docs/                 generated API reference
scripts/              patch_generated.py: re-applies the SDK's patches to the generated client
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

The tests create and delete real streams, so they need a Timeplus server:

| Variable | Meaning |
|----------|---------|
| `TIMEPLUS_HOST` | server URL, including the scheme |
| `TIMEPLUS_WORKSPACE` | workspace id |
| `TIMEPLUS_API_KEY` | API key; or use `TIMEPLUS_USERNAME` and `TIMEPLUS_PASSWORD` |
| `TIMEPLUS_REPLICATION_NUMBER` | replication factor for test streams (required; CI uses 3) |
| `TIMEPLUS_SQLALCHEMY_SCHEMA` | used by the SQLAlchemy tests |

```bash
make test                                   # all tests
pytest tests/test_stream.py -k <name>       # one test
pytest tests/test_no_server.py tests/test_generated_patches.py   # need no server
```

Files matching `env*.sh` are gitignored; keep your local settings there.

## Updating the REST API

1. Replace `spec/swagger.yaml` with the latest neutron API spec.
2. Run `make gen`. This needs the `swagger-codegen` (v2) CLI. It regenerates
   `src/swagger_client/`, `tests/generated/` and `docs/`, then runs
   `scripts/patch_generated.py`.
3. Run `make test`, then `make format`.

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
editing the generated file. `tests/test_generated_patches.py` fails if the
client is ever committed without the patches.

## Release

The version comes from the latest git tag (`vX.Y.Z`):

```bash
git tag vX.Y.Z && git push --tags
make build       # writes src/timeplus/version.py from the tag, builds sdist and wheel
make upload      # twine upload, using ./.pypirc (gitignored)
```
