#!/usr/bin/env python3
"""Re-apply the hand patches to the generated swagger client.

`make gen` overwrites src/swagger_client/ with fresh swagger-codegen output.
The SDK depends on three changes to that output, so `make gen` runs this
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


def _patch_alert_setter(text, field):
    return _replace_once(
        text,
        f"        if {field} is None:\n"
        f'            raise ValueError("Invalid value for `{field}`, must not be `None`")  # noqa: E501\n',
        f"        # if {field} is None:\n"
        f'        #     raise ValueError("Invalid value for `{field}`, must not be `None`")  # noqa: E501\n',
        f"alert {field} setter",
    )


def patch_alert_setters(text):
    """Alerts: allow `trigger_query` and `resolve_query` to be None.

    The generated setters raise ValueError on None; the SDK needs alerts
    with these fields unset to be accepted.
    """
    text, changed_trigger = _patch_alert_setter(text, "trigger_query")
    text, changed_resolve = _patch_alert_setter(text, "resolve_query")
    return text, changed_trigger or changed_resolve


PATCHES = [
    ("swagger_client/timeplus/queries_v1beta2_api.py", patch_query_streaming),
    ("swagger_client/rest.py", patch_rest_string_body),
    ("swagger_client/models/alert.py", patch_alert_setters),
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
