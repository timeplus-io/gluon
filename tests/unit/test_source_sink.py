from unittest import mock

import pytest

import swagger_client
from swagger_client.rest import ApiException
from timeplus import Sink, Source
from timeplus.error import TimeplusAPIError

SOURCES = swagger_client.SourcesV1beta2Api
SINKS = swagger_client.SinksV1beta2Api


def created(id):
    response = mock.Mock()
    response.to_dict.return_value = {"id": id}
    return response


# --- Source -----------------------------------------------------------------


def full_source(env):
    return Source(env).name("src").type("kafka").stream("s").properties({"topic": "t"})


@pytest.mark.parametrize("setter", ["name", "type", "stream", "properties"])
def test_source_create_requires_each_field(env, setter):
    values = {"name": "src", "type": "kafka", "stream": "s", "properties": {"topic": "t"}}
    del values[setter]
    source = Source(env)
    for key, value in values.items():
        getattr(source, key)(value)
    with pytest.raises(ApiException, match=f"{setter} is required"):
        source.create()


def test_source_create_sends_body_and_keeps_the_id(env, api):
    post = api(SOURCES, "v1beta2_sources_post", return_value=created("src-1"))
    source = full_source(env).description("d").create()
    post.assert_called_once_with(
        {"name": "src", "type": "kafka", "stream": "s", "properties": {"topic": "t"}, "description": "d"}
    )
    assert source.id() == "src-1"
    assert source.metadata() == {"id": "src-1"}


def test_source_id_missing_and_extra_arguments(env):
    with pytest.raises(ApiException):
        Source(env).id()
    with pytest.raises(ApiException):
        Source(env).id("a", "b")
    assert Source(env).id("src-1").id() == "src-1"


def test_source_operations_use_the_id(env, api):
    calls = {
        name: api(SOURCES, f"v1beta2_sources_id_{name}")
        for name in ("delete", "put", "start_post", "stop_post")
    }
    source = Source(env).id("src-1")
    source.delete()
    source.update({"description": "new"})
    assert source.start() is source
    assert source.stop() is source
    calls["delete"].assert_called_once_with("src-1")
    calls["put"].assert_called_once_with("src-1", {"description": "new"})
    calls["start_post"].assert_called_once_with("src-1")
    calls["stop_post"].assert_called_once_with("src-1")


def test_source_exist_start_stop_report_failure_as_false(env, api, http_error):
    error = http_error(404, b"{}")
    api(SOURCES, "v1beta2_sources_id_get", side_effect=error)
    api(SOURCES, "v1beta2_sources_id_start_post", side_effect=error)
    api(SOURCES, "v1beta2_sources_id_stop_post", side_effect=error)
    source = Source(env).id("gone")
    assert source.exist() is False
    assert source.start() is False
    assert source.stop() is False
    with pytest.raises(TimeplusAPIError, match="no such source"):
        source.get()


def test_source_exist_and_list(env, api):
    api(SOURCES, "v1beta2_sources_id_get")
    assert Source(env).id("src-1").exist() is True
    listed = [mock.Mock()]
    api(SOURCES, "v1beta2_sources_get", return_value=listed)
    assert Source(env).list() is listed


# --- Sink -------------------------------------------------------------------


def full_sink(env):
    return Sink(env).name("snk").type("http").query("select 1").properties({"url": "u"})


@pytest.mark.parametrize("setter", ["name", "type", "query", "properties"])
def test_sink_create_requires_each_field(env, setter):
    values = {"name": "snk", "type": "http", "query": "select 1", "properties": {"url": "u"}}
    del values[setter]
    sink = Sink(env)
    for key, value in values.items():
        getattr(sink, key)(value)
    with pytest.raises(ApiException, match=f"{setter} is required"):
        sink.create()


def test_sink_create_sends_body_and_keeps_the_id(env, api):
    post = api(SINKS, "v1beta2_sinks_post", return_value=created("snk-1"))
    sink = full_sink(env).description("d").create()
    post.assert_called_once_with(
        {"name": "snk", "type": "http", "query": "select 1", "properties": {"url": "u"}, "description": "d"}
    )
    assert sink.id() == "snk-1"


def test_sink_update_sends_what_is_set(env, api):
    put = api(SINKS, "v1beta2_sinks_id_put")
    full_sink(env).id("snk-1").update()
    put.assert_called_once_with(
        "snk-1", {"name": "snk", "type": "http", "query": "select 1", "properties": {"url": "u"}}
    )
    with pytest.raises(ApiException, match="name is required"):
        Sink(env).id("snk-1").update()


def test_sink_operations_use_the_id(env, api):
    delete = api(SINKS, "v1beta2_sinks_id_delete")
    start = api(SINKS, "v1beta2_sinks_id_start_post")
    stop = api(SINKS, "v1beta2_sinks_id_stop_post")
    sink = Sink(env).id("snk-1")
    sink.delete()
    assert sink.start() is sink
    assert sink.stop() is sink
    for call in (delete, start, stop):
        call.assert_called_once_with("snk-1")


def test_sink_exist_start_stop_report_failure_as_false(env, api, http_error):
    error = http_error(404, b"{}")
    api(SINKS, "v1beta2_sinks_id_get", side_effect=error)
    api(SINKS, "v1beta2_sinks_id_start_post", side_effect=error)
    api(SINKS, "v1beta2_sinks_id_stop_post", side_effect=error)
    sink = Sink(env).id("gone")
    assert (sink.exist(), sink.start(), sink.stop()) == (False, False, False)
    with pytest.raises(TimeplusAPIError, match="no such sink"):
        sink.get()
