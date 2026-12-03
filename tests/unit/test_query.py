from unittest import mock

import pytest

import swagger_client
from swagger_client.rest import ApiException
from timeplus import Query

QUERIES = swagger_client.QueriesV1beta2Api


def test_create_sends_sql_and_reads_the_query_event(env, api, sse):
    body = sse(
        ("query", '{"id": "q1", "result": {"header": [{"name": "a", "type": "int32"}]}}'),
        ("message", "[[1], [2]]"),
        ("message", "[[3]]"),
    )
    post = api(QUERIES, "v1beta2_queries_post", return_value=body)

    query = Query(env).sql("select a from s").create()

    request = post.call_args[0][0]
    assert request.sql == "select a from s"
    assert request.batching_policy is None
    assert query.id() == "q1"
    assert query.header() == [{"name": "a", "type": "int32"}]
    events = [(e.event, e.data) for e in query.result()]
    assert events == [("message", "[[1], [2]]"), ("message", "[[3]]")]


def test_create_sends_batching_policy(env, api, sse):
    post = api(QUERIES, "v1beta2_queries_post", return_value=sse(("query", '{"id": "q1"}')))
    Query(env).sql("select 1").batching_policy(100, 250).create()
    policy = post.call_args[0][0].batching_policy
    assert (policy.count, policy.time_ms) == (100, 250)


def test_create_with_no_events_has_empty_metadata(env, api):
    api(QUERIES, "v1beta2_queries_post", return_value=[])
    query = Query(env).sql("create stream s (a int32)").create()
    assert query.metadata() == {}
    assert query.header() == []
    assert list(query.result()) == []


def test_create_propagates_api_errors(env, api, http_error):
    api(QUERIES, "v1beta2_queries_post", side_effect=http_error(400, b"bad sql"))
    with pytest.raises(ApiException) as raised:
        Query(env).sql("selec").create()
    assert raised.value.status == 400


def test_id_setter_and_getter(env):
    assert Query(env).id("q9").id() == "q9"


def test_id_missing_has_a_message(env):
    with pytest.raises(ApiException) as error:
        Query(env).id()
    assert error.value.reason == "id is not provided"


def test_id_rejects_extra_arguments(env):
    with pytest.raises(ApiException):
        Query(env).id("a", "b")


def test_get_keeps_metadata_as_a_dict(env, api):
    # a stand-in for the generated Query model, which to_dict() flattens
    response = mock.Mock()
    response.to_dict.return_value = {"id": "q1", "status": "canceled", "result": None}
    get = api(QUERIES, "v1beta2_queries_id_get", return_value=response)
    query = Query(env).id("q1").get()
    get.assert_called_once_with(id="q1")
    assert isinstance(query.metadata(), dict)
    assert query.id() == "q1"
    assert query.metadata()["status"] == "canceled"
    assert query.header() == []


def test_cancel_and_delete_use_the_query_id(env, api):
    cancel = api(QUERIES, "v1beta2_queries_id_cancel_post")
    delete = api(QUERIES, "v1beta2_queries_id_delete")
    query = Query(env).id("q1")
    query.cancel()
    query.delete()
    cancel.assert_called_once_with(id="q1")
    delete.assert_called_once_with("q1")


def test_list_returns_the_api_response(env, api):
    queries = [mock.Mock(id="q1")]
    api(QUERIES, "v1beta2_queries_get", return_value=queries)
    assert Query(env).list() is queries


def test_analyze_sends_the_sql(env, api):
    result = swagger_client.SQLAnalyzeResult(is_streaming=True, query_type="SELECT")
    post = api(QUERIES, "v1beta2_sqlanalyze_post", return_value=result)
    assert Query(env).sql("select 1").analyze() is result
    assert post.call_args[0][0].sql == "select 1"
