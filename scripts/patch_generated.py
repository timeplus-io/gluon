#!/usr/bin/env python3
"""Re-apply the hand patches to the generated swagger client.

`make gen` overwrites src/swagger_client/ with fresh swagger-codegen output.
The SDK depends on a few changes to that output, so `make gen` runs this
script afterwards. Each patch is idempotent, and the script exits non-zero
if a patch target cannot be found, so a regenerated client is never left
silently unpatched.

Usage:
    python3 scripts/patch_generated.py            # apply
    python3 scripts/patch_generated.py --check    # verify only, write nothing
    python3 scripts/patch_generated.py --root DIR # DIR holds swagger_client/
"""

import argparse
import re
import sys
from pathlib import Path

DEFAULT_ROOT = Path(__file__).resolve().parent.parent / "src"


class PatchError(Exception):
    pass


def _replace_once(text, original, patched, what):
    """Return (new_text, changed). Raise PatchError if neither form is found."""
    if patched in text:
        return text, False
    count = text.count(original)
    if count != 1:
        raise PatchError(
            f"{what}: expected the generated code exactly once, found it {count} times. "
            "The generator output has changed; update scripts/patch_generated.py."
        )
    return text.replace(original, patched), True


def patch_query_streaming(text):
    """Streaming queries: do not preload the query POST response.

    timeplus/query.py wraps the raw urllib3 response in an SSE client to
    stream results, so `v1beta2_queries_post` must default
    `_preload_content` to False. Every other method keeps True.
    """
    match = re.search(
        r"    def v1beta2_queries_post_with_http_info\(.*?(?=\n    def |\Z)",
        text,
        re.DOTALL,
    )
    if match is None:
        raise PatchError(
            "query streaming: v1beta2_queries_post_with_http_info not found. "
            "The query API was renamed; update scripts/patch_generated.py."
        )
    body, changed = _replace_once(
        match.group(0),
        "_preload_content=params.get('_preload_content', True)",
        "_preload_content=params.get('_preload_content', False)",
        "query streaming",
    )
    return text[: match.start()] + body + text[match.end():], changed


def patch_rest_string_body(text):
    """String bodies: send a str body as-is instead of JSON-encoding it again.

    A body that is already a serialized string must not be passed through
    json.dumps a second time.
    """
    return _replace_once(
        text,
        "                    if body is not None:\n"
        "                        request_body = json.dumps(body)\n",
        "                    if not isinstance(body, str):\n"
        "                        request_body = json.dumps(body)\n"
        "                    else:\n"
        "                        request_body = body\n",
        "rest string body",
    )


def _allow_none(text, field, what):
    """Comment out the generated `must not be None` check in a model setter."""
    if re.search(rf"^ *# if {field} is None:", text, re.MULTILINE):
        return text, False
    return _replace_once(
        text,
        f"        if {field} is None:\n"
        f'            raise ValueError("Invalid value for `{field}`, must not be `None`")  # noqa: E501\n',
        f"        # if {field} is None:\n"
        f'        #     raise ValueError("Invalid value for `{field}`, must not be `None`")  # noqa: E501\n',
        f"{what} {field} setter",
    )


def _allow_none_fields(what, fields):
    def patch(text):
        changed = False
        for field in fields:
            text, field_changed = _allow_none(text, field, what)
            changed = changed or field_changed
        return text, changed

    return patch


# The spec marks these response fields as required, but the server omits or
# nulls them, and the generated setters would raise ValueError while the
# response is being deserialized -- after the server has done the work.

# Alerts come back without trigger_query / resolve_query.
patch_alert_setters = _allow_none_fields("alert", ["trigger_query", "resolve_query"])

# Some statements return a query result with no header.
patch_query_result_header = _allow_none_fields("query result", ["header"])

# Views, and materialized views in particular, come back without several of
# these (https://github.com/timeplus-io/gluon/issues/100).
patch_view_setters = _allow_none_fields(
    "view",
    [
        "description",
        "logstore_retention_bytes",
        "logstore_retention_ms",
        "materialized",
        "target_stream",
        "ttl",
        "ttl_expression",
    ],
)


def patch_stream_mode(text):
    """Streams: accept an empty `mode`, which the server returns for mutable streams."""
    return _replace_once(
        text,
        'allowed_values = ["append", "changelog", "changelog_kv", "versioned_kv"]  # noqa: E501',
        'allowed_values = ["append", "changelog", "changelog_kv", "versioned_kv", ""]  # noqa: E501',
        "stream mode",
    )


def patch_api_client_basic_auth(text):
    """Username/password auth: send an HTTP Basic `Authorization` header.

    The spec only declares API-key auth, so the generated client never sends
    the username and password set on the configuration.
    """
    text, changed_import = _replace_once(
        text,
        "import tempfile\n\n",
        "import tempfile\nimport base64\n\n",
        "basic auth import",
    )
    anchor = (
        "        # auth setting\n"
        "        self.update_params_for_auth(header_params, query_params, auth_settings)\n"
    )
    text, changed_header = _replace_once(
        text,
        anchor,
        "        if self.configuration.username and self.configuration.password:\n"
        '            auth_header = f"{self.configuration.username}:{self.configuration.password}"\n'
        "            header_params['Authorization'] = 'Basic ' + base64.b64encode(auth_header.encode()).decode()\n"
        "\n" + anchor,
        "basic auth header",
    )
    return text, changed_import or changed_header


def patch_api_client_del(text):
    """Do not raise from ApiClient.__del__ when the pool is already gone at interpreter exit."""
    return _replace_once(
        text,
        "    def __del__(self):\n"
        "        self.pool.close()\n",
        "    def __del__(self):\n"
        "        try: # TODO: skip close exection\n"
        "            self.pool.close()\n"
        "        except Exception:\n"
        "            pass\n",
        "api client __del__",
    )


PATCHES = [
    ("swagger_client/timeplus/queries_v1beta2_api.py", patch_query_streaming),
    ("swagger_client/rest.py", patch_rest_string_body),
    ("swagger_client/api_client.py", patch_api_client_basic_auth),
    ("swagger_client/api_client.py", patch_api_client_del),
    ("swagger_client/models/alert.py", patch_alert_setters),
    ("swagger_client/models/query_result.py", patch_query_result_header),
    ("swagger_client/models/stream.py", patch_stream_mode),
    ("swagger_client/models/view.py", patch_view_setters),
]


def run(root, check=False):
    """Apply (or check) all patches under root. Return a list of problems."""
    problems = []
    for relative, patch in PATCHES:
        path = Path(root) / relative
        if not path.is_file():
            problems.append(f"{relative}: file not found")
            continue
        text = path.read_text(encoding="utf-8")
        try:
            patched, changed = patch(text)
        except PatchError as error:
            problems.append(f"{relative}: {error}")
            continue
        if not changed:
            print(f"ok       {relative}")
        elif check:
            problems.append(f"{relative}: patch is missing")
        else:
            path.write_text(patched, encoding="utf-8")
            print(f"patched  {relative}")
    return problems


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--check", action="store_true", help="verify only, write nothing")
    parser.add_argument("--root", default=DEFAULT_ROOT, help="directory that holds swagger_client/")
    args = parser.parse_args()

    problems = run(args.root, check=args.check)
    for problem in problems:
        print(f"ERROR    {problem}", file=sys.stderr)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
