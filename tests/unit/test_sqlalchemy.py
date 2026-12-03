import inspect
from importlib import metadata
from unittest import mock

import pytest
import sqlalchemy
from sqlalchemy import types
from sqlalchemy.engine import make_url

import swagger_client
from timeplus.error import Error
from timeplus.sqlalchemy import TimeplusDialect


def column(name, type_, nullable=False, default=""):
    col = mock.Mock(type=type_, nullable=nullable, default=default)
    col.name = name
    return col


def named(name, **attrs):
    item = mock.Mock(**attrs)
    item.name = name
    return item


@pytest.fixture
def connection():
    """A SQLAlchemy connection whose DB API connection is a mock."""
    conn = mock.Mock()
    return conn, conn._dbapi_connection.connection


def test_dialect_is_registered_as_entry_point():
    entry_points = metadata.entry_points()
    if hasattr(entry_points, "select"):
        group = entry_points.select(group="sqlalchemy.dialects")
    else:  # Python 3.8 / 3.9
        group = entry_points.get("sqlalchemy.dialects", [])
    registered = {ep.name: ep.value for ep in group}
    assert registered.get("timeplus") == "timeplus.sqlalchemy:TimeplusDialect"


def test_create_engine_finds_the_dialect_without_registration():
    engine = sqlalchemy.create_engine("timeplus://user:secret@host.example/default")
    assert isinstance(engine.dialect, TimeplusDialect)


def test_connect_args_from_url():
    dialect = TimeplusDialect()
    args, kwargs = dialect.create_connect_args(make_url("timeplus://user:secret@host.example/default"))
    assert args == []
    assert kwargs == {
        "host": "host.example",
        "port": 443,
        "user": "user",
        "password": "secret",
        "path": "default",
        "scheme": "https",
        "context": {},
    }


def test_connect_args_scheme_from_the_url():
    dialect = TimeplusDialect()
    _, kwargs = dialect.create_connect_args(make_url("timeplus://user:secret@localhost:8000/default?scheme=http"))
    assert (kwargs["scheme"], kwargs["host"], kwargs["port"], kwargs["path"]) == ("http", "localhost", 8000, "default")


def test_connect_args_explicit_port_and_api_key_only():
    dialect = TimeplusDialect()
    _, kwargs = dialect.create_connect_args(make_url("timeplus://:apikey@host.example:8000/ws"))
    assert (kwargs["port"], kwargs["user"], kwargs["password"]) == (8000, None, "apikey")


def test_engine_runs_a_query_end_to_end(api, sse):
    queries = swagger_client.QueriesV1beta2Api
    api(queries, "v1beta2_sqlanalyze_post", return_value=mock.Mock(is_streaming=False, query_type="SELECT"))
    body = sse(
        ("query", '{"id": "q1", "result": {"header": [{"name": "n", "type": "uint8"}]}}'),
        ("message", "[[1]]"),
    )
    post = api(queries, "v1beta2_queries_post", side_effect=lambda request: list(body))
    api(queries, "v1beta2_queries_id_cancel_post")
    engine = sqlalchemy.create_engine("timeplus://user:secret@host.example/default")
    with engine.connect() as conn:
        rows = conn.execute(sqlalchemy.text("select 1 as n")).fetchall()
    assert [tuple(r) for r in rows] == [(1,)]
    assert post.call_args[0][0].sql == "select 1 as n"


def test_has_table_accepts_sqlalchemy_2_keywords(connection):
    conn, api_connection = connection
    api_connection._exist_table.return_value = True
    assert TimeplusDialect().has_table(conn, "s", schema=None, info_cache={})
    api_connection._exist_table.assert_called_once_with("s")
    assert "kw" in inspect.signature(TimeplusDialect.has_table).parameters


def test_table_and_view_names(connection):
    conn, api_connection = connection
    api_connection._list_table.return_value = [named("s"), named("t")]
    api_connection._list_view.return_value = [
        named("v", materialized=False),
        named("mv", materialized=True),
    ]
    dialect = TimeplusDialect()
    assert dialect.get_table_names(conn) == ["s", "t"]
    assert dialect.get_view_names(conn) == ["v"]
    assert dialect.get_materialized_view_names(conn) == ["mv"]
    assert dialect.get_schema_names(conn) == ["default"]


def test_get_columns_of_a_stream(connection):
    conn, api_connection = connection
    api_connection._exist_table.return_value = True
    api_connection._get_table.return_value.metadata.return_value.columns = [
        column("id", "uint64"),
        column("price", "float64", nullable=True),
        column("name", "string"),
        column("ok", "bool"),
        column("ts", "datetime64(3)"),
    ]
    columns = TimeplusDialect().get_columns(conn, "s")
    assert [(c["name"], c["type"], c["nullable"]) for c in columns] == [
        ("id", types.BigInteger, False),
        ("price", types.Float, True),
        ("name", types.String, False),
        ("ok", types.Boolean, False),
        ("ts", types.DateTime, False),
    ]


def test_get_columns_of_a_view(connection):
    conn, api_connection = connection
    api_connection._exist_table.return_value = False
    api_connection._exist_view.return_value = True
    api_connection._get_view.return_value.metadata.return_value.columns = [column("n", "int32")]
    assert TimeplusDialect().get_columns(conn, "v")[0]["type"] is types.BigInteger


def test_get_columns_of_unknown_name_raises(connection):
    conn, api_connection = connection
    api_connection._exist_table.return_value = False
    api_connection._exist_view.return_value = False
    with pytest.raises(Error, match="no such table or view"):
        TimeplusDialect().get_columns(conn, "missing")


def test_unknown_column_type_falls_back_to_string_with_a_warning():
    with pytest.warns(sqlalchemy.exc.SAWarning, match="Failed to map column"):
        assert TimeplusDialect()._map_type(column("j", "json")) is types.String


def test_do_ping(connection):
    dbapi_connection = mock.Mock()
    assert TimeplusDialect().do_ping(dbapi_connection) is True
    dbapi_connection.execute.assert_called_once_with("SELECT 1")
    dbapi_connection.execute.side_effect = RuntimeError("down")
    assert TimeplusDialect().do_ping(dbapi_connection) is False


@pytest.mark.parametrize(
    "sql_type, expected",
    [
        (types.Integer(), "integer"),
        (types.BigInteger(), "integer"),
        (types.REAL(), "float"),
        (types.DECIMAL(), "float"),
        (types.Numeric(), "integer"),
        (types.Boolean(), "bool"),
        (types.String(), "string"),
        (types.Text(), "string"),
        (types.Date(), "date"),
        (types.DateTime(), "datetime"),
        (types.LargeBinary(), "string"),
    ],
)
def test_type_compiler(sql_type, expected):
    assert TimeplusDialect().type_compiler.process(sql_type) == expected


def test_constraints_are_reported_as_empty(connection):
    conn, _ = connection
    dialect = TimeplusDialect()
    assert dialect.get_pk_constraint(conn, "s") == {"constrained_columns": [], "name": None}
    assert dialect.get_foreign_keys(conn, "s") == []
    assert dialect.get_indexes(conn, "s") == []
    assert dialect.get_unique_constraints(conn, "s") == []
    assert dialect.get_check_constraints(conn, "s") == []
