"""What actually goes on the wire, with urllib3 replaced by a mock.

These run the whole stack (SDK wrapper -> generated client -> REST layer) and
cover the hand patches to the generated client from scripts/patch_generated.py.
"""

import base64
import json
from unittest import mock

import pytest
import urllib3

import swagger_client
from swagger_client.rest import ApiException
from timeplus import Environment, Query, Stream, View


def response(status=200, body=b"[]", reason="OK"):
    r = mock.Mock(status=status, reason=reason, data=body)
    r.getheaders.return_value = {}
    return r


@pytest.fixture
def wire(monkeypatch):
    """Capture HTTP requests; reply with whatever `wire.return_value` is."""
    request = mock.Mock(return_value=response())
    monkeypatch.setattr(urllib3.PoolManager, "request", request)
    return request


def sent(wire):
    (method, url), kwargs = wire.call_args
    return method, url, kwargs


def test_list_streams_request_line(env, wire):
    assert Stream(env).list() == []
    method, url, _ = sent(wire)
    assert (method, url) == ("GET", "https://example.invalid/default/api/v1beta2/streams")


def test_username_and_password_are_sent_as_basic_auth(wire):
    env = Environment().address("https://example.invalid").workspace("default")
    env.username("user").password("secret")
    Stream(env).list()
    headers = sent(wire)[2]["headers"]
    assert headers["Authorization"] == "Basic " + base64.b64encode(b"user:secret").decode()


def test_api_key_is_sent_as_header_without_basic_auth(wire):
    key = "tpk_abcdefghijkl_secret"
    env = Environment().address("https://example.invalid").workspace("ws").apikey(key)
    Stream(env).list()
    headers = sent(wire)[2]["headers"]
    assert headers["X-Api-Key"] == key
    assert "Authorization" not in headers


def test_compact_ingest_sends_json(env, wire):
    Stream(env).name("s").ingest(columns=["a"], rows=[[1], [2]])
    method, url, kwargs = sent(wire)
    assert (method, url) == ("POST", "https://example.invalid/default/api/v1beta2/streams/s/ingest")
    assert json.loads(kwargs["body"]) == {"columns": ["a"], "data": [[1], [2]]}


def test_text_ingest_sends_the_payload_unchanged(env, wire):
    payload = '{"a": 1}\n{"a": 2}'
    Stream(env).name("s").ingest(payload=payload, format="streaming")
    _, url, kwargs = sent(wire)
    assert url == "https://example.invalid/default/api/v1beta2/streams/s/ingest?format=streaming"
    # a str body must not be JSON-encoded a second time
    assert kwargs["body"] == payload


def test_query_create_streams_the_response(env, wire):
    # an unread urllib3 response: iterating it yields the body in chunks
    streaming = mock.MagicMock(status=200, reason="OK")
    streaming.__iter__.return_value = iter(
        [
            b'event: query\ndata: {"id": "q1", "result": {"header": []}}\n\n',
            b"event: message\ndata: [[1]]\n\n",
        ]
    )
    wire.return_value = streaming
    query = Query(env).sql("select 1").create()
    method, url, kwargs = sent(wire)
    assert (method, url) == ("POST", "https://example.invalid/default/api/v1beta2/queries")
    assert json.loads(kwargs["body"])["sql"] == "select 1"
    # the response must not be read up front, or streaming queries never return
    assert kwargs["preload_content"] is False
    assert query.id() == "q1"
    assert [e.data for e in query.result()] == ["[[1]]"]


def test_view_response_with_missing_fields_deserializes(env, wire):
    # the server omits materialized/target_stream/ttl for some views
    wire.return_value = response(body=b'{"name": "mv", "query": "select 1", "columns": []}')
    view = View(env).name("mv").query("select 1").materialized(True).create()
    metadata = view.metadata()
    assert (metadata.name, metadata.materialized, metadata.target_stream) == ("mv", None, None)


def test_http_error_becomes_api_exception_with_status_and_body(env, wire):
    wire.return_value = response(status=400, body=b'{"code": 57, "message": "exists"}', reason="Bad Request")
    with pytest.raises(ApiException) as raised:
        Stream(env).name("s").column("a", "integer").create()
    assert raised.value.status == 400
    body = raised.value.body
    assert "exists" in (body.decode() if isinstance(body, bytes) else body)


def test_api_client_can_be_garbage_collected_quietly():
    client = swagger_client.ApiClient()
    client.pool.close()
    client.__del__()  # must not raise even if the pool is already closed
