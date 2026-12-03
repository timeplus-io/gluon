from unittest import mock

import pytest

import swagger_client
from swagger_client.rest import ApiException
from timeplus import Stream
from timeplus.error import TimeplusAPIError

STREAMS = swagger_client.StreamsV1beta2Api


def test_create_requires_name_and_columns(env):
    with pytest.raises(ApiException):
        Stream(env).name("s").create()
    with pytest.raises(ApiException):
        Stream(env).column("a", "integer").create()


def test_metadata_is_none_before_create_or_get(env):
    assert Stream(env).name("s").metadata() is None


def test_create_sends_only_what_was_set(env, api, endpoint):
    post = endpoint("POST", "/v1beta2/streams", return_value="created")
    stream = Stream(env).name("s").column("a", "integer").column("b", "string")
    assert stream.create() is stream
    body = post.call_args[0][0]
    assert body["name"] == "s"
    assert body["columns"] == [{"name": "a", "type": "integer"}, {"name": "b", "type": "string"}]
    assert body["mode"] == "append"  # the default
    unset = set(body) - {"name", "columns", "mode"}
    assert unset and all(body[key] is None for key in unset)
    assert stream.metadata() == "created"


def test_create_sends_every_option(env, api, endpoint):
    post = endpoint("POST", "/v1beta2/streams")
    (
        Stream(env)
        .name("s")
        .column("ts", "datetime64")
        .event_time_column("ts")
        .event_time_timezone("UTC")
        .logstore_retention_bytes(1024)
        .logstore_retention_ms(60000)
        .ttl_expression("to_datetime(ts) + INTERVAL 1 DAY")
        .description("a stream")
        .mode("versioned_kv")
        .primary_key("ts")
        .replication_factor(3)
        .shards(2)
        .engine("Stream")
        .create()
    )
    body = post.call_args[0][0]
    assert body == {
        "name": "s",
        "columns": [{"name": "ts", "type": "datetime64"}],
        "event_time_column": "ts",
        "event_time_timezone": "UTC",
        "logstore_retention_bytes": 1024,
        "logstore_retention_ms": 60000,
        "ttl_expression": "to_datetime(ts) + INTERVAL 1 DAY",
        "description": "a stream",
        "mode": "versioned_kv",
        "primary_key": "ts",
        "replication_factor": 3,
        "shards": 2,
        "engine": "Stream",
    }


def test_event_time_cloumn_is_a_deprecated_alias(env):
    assert Stream(env).event_time_column("ts")._event_time_column == "ts"
    with pytest.warns(DeprecationWarning, match="event_time_column"):
        assert Stream(env).event_time_cloumn("ts")._event_time_column == "ts"


def test_create_propagates_api_errors(env, api, http_error, endpoint):
    endpoint("POST", "/v1beta2/streams", side_effect=http_error(400, b"exists"))
    with pytest.raises(ApiException):
        Stream(env).name("s").column("a", "integer").create()


def test_list_exist_get_delete(env, api):
    listed = [mock.Mock(), mock.Mock()]
    listed[0].name, listed[1].name = "s", "t"
    api(STREAMS, "v1beta2_streams_get", return_value=listed)
    assert Stream(env).list() is listed
    assert Stream(env).name("t").exist()
    assert not Stream(env).name("missing").exist()

    get = api(STREAMS, "v1beta2_streams_name_get", return_value="meta")
    assert Stream(env).name("s").get().metadata() == "meta"
    get.assert_called_once_with("s")

    delete = api(STREAMS, "v1beta2_streams_name_delete")
    Stream(env).name("s").delete()
    delete.assert_called_once_with("s")


def test_get_missing_stream_raises_timeplus_api_error(env, api, http_error):
    api(STREAMS, "v1beta2_streams_name_get", side_effect=http_error(404, b"{}"))
    with pytest.raises(TimeplusAPIError, match="no such stream"):
        Stream(env).name("missing").get()


# --- ingest -----------------------------------------------------------------


def test_ingest_columns_keyword(env, api):
    post = api(STREAMS, "v1beta2_streams_name_ingest_post")
    Stream(env).name("s").ingest(columns=["id", "name"], rows=[[1, "a"]])
    sent = post.call_args[1]
    assert (sent["query"].columns, sent["query"].data, sent["name"]) == (["id", "name"], [[1, "a"]], "s")


def test_ingest_positional(env, api):
    post = api(STREAMS, "v1beta2_streams_name_ingest_post")
    Stream(env).name("s").ingest(["id"], [[1]])
    assert post.call_args[1]["query"].columns == ["id"]


def test_ingest_colums_is_a_deprecated_alias(env, api):
    post = api(STREAMS, "v1beta2_streams_name_ingest_post")
    with pytest.warns(DeprecationWarning, match="columns"):
        Stream(env).name("s").ingest(colums=["id"], rows=[[2]])
    assert post.call_args[1]["query"].columns == ["id"]


@pytest.mark.parametrize("format", ["raw", "lines", "streaming"])
def test_ingest_text_payload(env, api, format):
    post = api(STREAMS, "v1beta2_streams_name_ingest_post")
    Stream(env).name("s").ingest(payload='{"a": 1}', format=format)
    post.assert_called_once_with(name="s", query='{"a": 1}', format=format)


def test_ingest_propagates_api_errors(env, api, http_error):
    api(STREAMS, "v1beta2_streams_name_ingest_post", side_effect=http_error(500, b"timeout"))
    with pytest.raises(ApiException):
        Stream(env).name("s").ingest(["id"], [[1]])
