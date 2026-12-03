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


def patch_api_package_imports(text):
    """Import the API classes from `swagger_client.timeplus`.

    swagger-codegen 2.4.54 writes the API modules to swagger_client/timeplus/
    but imports them as the top-level package `timeplus`, which is the SDK.
    """
    original = "\nfrom timeplus."
    patched = "\nfrom swagger_client.timeplus."
    if original not in text:
        if patched in text:
            return text, False
        raise PatchError(
            "api package imports: found no API imports. "
            "The generator output has changed; update scripts/patch_generated.py."
        )
    return text.replace(original, patched), True


def patch_send_configured_credentials(text):
    """Send the configured credentials to every endpoint that needs authentication.

    The generated client sends only the kinds of credential the spec lists for
    an endpoint. Most endpoints list only username/password, so a call made
    with an API key would go out with no credentials at all and come back as a
    bare 401. Sending the key lets the server decide, and answer with its own
    message ("this endpoint is outside the api key's scope").
    """
    return _replace_once(
        text,
        "        for auth in auth_settings:\n"
        "            auth_setting = self.configuration.auth_settings().get(auth)\n",
        "        configured = self.configuration.auth_settings()\n"
        "        for auth in sorted(configured):\n"
        "            auth_setting = configured.get(auth)\n",
        "send configured credentials",
    )


def patch_client_side_validation(text):
    """Do not validate what the server sends back.

    The spec marks many response fields as required or as enums, but the
    server omits or nulls some of them and adds new enum values over time.
    With validation on, the generated model setters raise ValueError while a
    response is being deserialized -- after the server has done the work
    (https://github.com/timeplus-io/gluon/issues/100). The server validates
    requests itself, so nothing is lost by turning this off.
    """
    return _replace_once(
        text,
        "        self.client_side_validation = True\n",
        "        self.client_side_validation = False\n",
        "client side validation",
    )


def patch_api_client_del(text):
    """Do not raise from ApiClient.__del__ when the pool is already gone at interpreter exit."""
    return _replace_once(
        text,
        "    def __del__(self):\n"
        "        if self._pool is not None:\n"
        "            self._pool.close()\n"
        "            self._pool.join()\n",
        "    def __del__(self):\n"
        "        try:\n"
        "            if self._pool is not None:\n"
        "                self._pool.close()\n"
        "                self._pool.join()\n"
        "        except Exception:\n"
        "            pass\n",
        "api client __del__",
    )


PATCHES = [
    ("swagger_client/__init__.py", patch_api_package_imports),
    ("swagger_client/timeplus/__init__.py", patch_api_package_imports),
    ("swagger_client/timeplus/queries_v1beta2_api.py", patch_query_streaming),
    ("swagger_client/rest.py", patch_rest_string_body),
    ("swagger_client/configuration.py", patch_client_side_validation),
    ("swagger_client/api_client.py", patch_api_client_del),
    ("swagger_client/api_client.py", patch_send_configured_credentials),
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
