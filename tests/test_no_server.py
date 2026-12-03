"""Tests that need no Timeplus server: the REST client is mocked."""

import datetime
import decimal
import inspect
import warnings
from importlib import metadata
from unittest import mock

import pytest
from sqlalchemy.engine import make_url

import swagger_client
from timeplus import Alert, Environment, ExternalStream, Query, Schema, Stream
from timeplus.dbapi import Cursor, apply_parameters
from timeplus.error import DatabaseError, EndpointNotFoundError, ProgrammingError
from timeplus.sqlalchemy import TimeplusDialect


@pytest.fixture
def env():
    return Environment().address("https://example.invalid").workspace("default")


def sse(*events):
    """A fake streaming response body, as urllib3 would yield it."""
    return [f"event: {name}\ndata: {data}\n\n".encode() for name, data in events]


# --- dbapi parameter escaping (#101) ---------------------------------------


def test_escape_int_list():
    sql = apply_parameters("select * from t where id in (%(ids)s)", {"ids": [1, 2]})
    assert sql == "select * from t where id in (1, 2)"


def test_escape_mixed_tuple():
    sql = apply_parameters("select %(v)s", {"v": ("a", 1, None, True)})
    assert sql == "select 'a', 1, NULL, TRUE"


def test_escape_none_is_null():
    assert apply_parameters("select %(x)s", {"x": None}) == "select NULL"


def test_escape_datetime_date_decimal():
    sql = apply_parameters(
        "select %(t)s, %(d)s, %(n)s",
        {
            "t": datetime.datetime(2026, 12, 1, 8, 30, 0, 250000),
            "d": datetime.date(2026, 12, 1),
            "n": decimal.Decimal("1.50"),
        },
    )
    assert sql == "select '2026-12-01 08:30:00.250000', '2026-12-01', 1.50"


def test_escape_string_still_quoted():
    assert apply_parameters("select %(s)s", {"s": "it's"}) == "select 'it''s'"


def test_escape_unsupported_type_raises():
    with pytest.raises(ProgrammingError, match="bytes"):
        apply_parameters("select %(b)s", {"b": b"raw"})


# --- dbapi cursor on statements that return no rows (#102) -----------------


def cursor_with_response(env, body, query_type="CREATE"):
    cursor = Cursor(env)
    analyze = mock.Mock(is_streaming=False, query_type=query_type)
    patches = [
        mock.patch.object(Query, "analyze", return_value=analyze),
        mock.patch.object(
            swagger_client.QueriesV1beta2Api, "v1beta2_queries_post", return_value=body
        ),
    ]
    for p in patches:
        p.start()
    return cursor, patches


def test_cursor_execute_ddl_returns_normally(env):
    cursor, patches = cursor_with_response(env, body=[])
    try:
        assert cursor.execute("create stream s (a int32)") is cursor
        assert cursor.description is None
        assert cursor.rowcount == -1
        assert cursor.fetchall() == []
        assert cursor.fetchone() is None
        cursor.close()  # nothing to cancel; must not raise
    finally:
        for p in patches:
            p.stop()


def test_cursor_execute_select_still_returns_rows(env):
    body = sse(
        ("query", '{"id": "q1", "result": {"header": [{"name": "a", "type": "int32"}]}}'),
        ("message", "[[1], [2]]"),
    )
    cursor, patches = cursor_with_response(env, body=body, query_type="SELECT")
    try:
        cursor.execute("select a from table(s)")
        assert [d[0] for d in cursor.description] == ["a"]
        assert [tuple(row) for row in cursor.fetchall()] == [(1,), (2,)]
    finally:
        for p in patches:
            p.stop()


def test_cursor_execute_failure_raises_database_error(env):
    cursor = Cursor(env)
    error = swagger_client.rest.ApiException(status=400, reason="Bad Request")
    with mock.patch.object(Query, "analyze", side_effect=error):
        with pytest.raises(DatabaseError, match="Bad Request"):
            cursor.execute("create stream")


# --- Query metadata after get() (#104) -------------------------------------


def test_query_id_after_get(env):
    response = mock.Mock()
    response.to_dict.return_value = {"id": "q1", "status": "canceled", "result": None}
    with mock.patch.object(
        swagger_client.QueriesV1beta2Api, "v1beta2_queries_id_get", return_value=response
    ) as get:
        query = Query(env).id("q1").get()
        get.assert_called_once_with(id="q1")
    assert query.id() == "q1"
    assert isinstance(query.metadata(), dict)
    assert query.header() == []


def test_query_id_missing_has_a_message(env):
    with pytest.raises(swagger_client.rest.ApiException) as error:
        Query(env).id()
    assert error.value.reason == "id is not provided"


# --- Stream.ingest keyword (#105) ------------------------------------------


def test_ingest_accepts_columns_keyword(env):
    with mock.patch.object(
        swagger_client.StreamsV1beta2Api, "v1beta2_streams_name_ingest_post"
    ) as post:
        Stream(env).name("s").ingest(columns=["id", "name"], rows=[[1, "a"]])
    body, name = post.call_args[0]
    assert (body.columns, body.data, name) == (["id", "name"], [[1, "a"]], "s")


def test_ingest_positional_and_deprecated_colums(env):
    with mock.patch.object(
        swagger_client.StreamsV1beta2Api, "v1beta2_streams_name_ingest_post"
    ) as post:
        Stream(env).name("s").ingest(["id"], [[1]])
        assert post.call_args[0][0].columns == ["id"]
        with pytest.warns(DeprecationWarning, match="columns"):
            Stream(env).name("s").ingest(colums=["id"], rows=[[2]])
        assert post.call_args[0][0].columns == ["id"]


def test_event_time_column_spelling(env):
    stream = Stream(env).event_time_column("ts")
    assert stream._event_time_column == "ts"
    with pytest.warns(DeprecationWarning, match="event_time_column"):
        assert Stream(env).event_time_cloumn("ts")._event_time_column == "ts"


# --- SQLAlchemy dialect (#103) ---------------------------------------------


def test_dialect_is_registered_as_entry_point():
    entry_points = metadata.entry_points()
    if hasattr(entry_points, "select"):
        group = entry_points.select(group="sqlalchemy.dialects")
    else:  # Python 3.8 / 3.9
        group = entry_points.get("sqlalchemy.dialects", [])
    registered = {ep.name: ep.value for ep in group}
    assert registered.get("timeplus") == "timeplus.sqlalchemy:TimeplusDialect"


def test_has_table_accepts_sqlalchemy_2_keywords():
    connection = mock.Mock()
    connection._dbapi_connection.connection._exist_table.return_value = True
    assert TimeplusDialect().has_table(connection, "s", schema=None, info_cache={})
    assert "kw" in inspect.signature(TimeplusDialect.has_table).parameters


def test_dialect_default_port_matches_https():
    dialect = TimeplusDialect()
    _, kwargs = dialect.create_connect_args(make_url("timeplus://u:p@host/default"))
    assert (kwargs["scheme"], kwargs["port"]) == ("https", 443)
    _, kwargs = dialect.create_connect_args(make_url("timeplus://u:p@host:8000/default"))
    assert kwargs["port"] == 8000


# --- generated models accept what the server sends (#100) ------------------


def test_view_response_with_missing_fields_deserializes():
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        client = swagger_client.ApiClient()
    response = mock.Mock(data='{"name": "mv", "query": "select 1", "columns": []}')
    view = client.deserialize(response, "View")
    assert (view.name, view.materialized, view.target_stream) == ("mv", None, None)


# --- endpoints the server does not serve (#106) ----------------------------


def http_error(status, body):
    response = mock.Mock(status=status, reason="Not Found", data=body)
    response.getheaders.return_value = {}
    return swagger_client.rest.ApiException(http_resp=response)


def test_alert_list_on_server_without_the_route(env):
    error = http_error(404, b"404 page not found\n")
    with mock.patch.object(
        swagger_client.AlertsV1beta2Api, "v1beta2_alerts_get", side_effect=error
    ):
        with pytest.raises(EndpointNotFoundError) as raised:
            Alert(env).list()
    assert raised.value.status == 404
    assert "listing alerts is not supported by this Timeplus server" in str(raised.value)
    # still an ApiException, so existing handlers keep working
    assert isinstance(raised.value, swagger_client.rest.ApiException)


def test_schema_create_on_server_without_the_route(env):
    error = http_error(404, b"404 page not found\n")
    with mock.patch.object(
        swagger_client.SchemasV1beta2Api, "v1beta2_schemas_post", side_effect=error
    ):
        with pytest.raises(EndpointNotFoundError, match="creating a schema is not supported"):
            Schema(env).name("s").type("Protobuf").content("syntax").create()


def test_api_level_404_is_not_rewritten(env):
    error = http_error(404, b'{"code": 404, "message": "no such schema"}')
    with mock.patch.object(
        swagger_client.SchemasV1beta2Api, "v1beta2_schemas_post", side_effect=error
    ):
        with pytest.raises(swagger_client.rest.ApiException) as raised:
            Schema(env).name("s").type("Protobuf").content("syntax").create()
    assert not isinstance(raised.value, EndpointNotFoundError)


def test_external_stream_create_on_server_without_the_route(env):
    error = http_error(404, b"404 page not found")
    with mock.patch.object(
        swagger_client.ExternalStreamsV1beta2Api,
        "v1beta2_external_streams_post",
        side_effect=error,
    ):
        with pytest.raises(EndpointNotFoundError, match="creating an external stream"):
            ExternalStream(env).name("e").add_column("raw", "string").add_settings("type", "kafka").create()
