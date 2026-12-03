import datetime
import decimal
from unittest import mock

import pytest

import swagger_client
from swagger_client.rest import ApiException
from timeplus import Query, connect
from timeplus.dbapi import Cursor, apply_parameters
from timeplus.error import DatabaseError, Error, ProgrammingError

QUERIES = swagger_client.QueriesV1beta2Api

# --- parameter escaping -----------------------------------------------------


def test_no_parameters_leaves_sql_untouched():
    assert apply_parameters("select 100 % 3", None) == "select 100 % 3"


def test_escape_int_list():
    sql = apply_parameters("select * from t where id in (%(ids)s)", {"ids": [1, 2]})
    assert sql == "select * from t where id in (1, 2)"


def test_escape_mixed_tuple():
    sql = apply_parameters("select %(v)s", {"v": ("a", 1, None, True)})
    assert sql == "select 'a', 1, NULL, TRUE"


def test_escape_none_is_null():
    assert apply_parameters("select %(x)s", {"x": None}) == "select NULL"


def test_escape_bool_is_not_treated_as_int():
    assert apply_parameters("select %(a)s, %(b)s", {"a": True, "b": False}) == "select TRUE, FALSE"


def test_escape_numbers():
    assert apply_parameters("select %(i)s, %(f)s", {"i": 7, "f": 1.5}) == "select 7, 1.5"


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


def test_escape_string_quotes_are_doubled():
    assert apply_parameters("select %(s)s", {"s": "it's"}) == "select 'it''s'"


def test_escape_star_is_not_quoted():
    assert apply_parameters("select %(c)s from t", {"c": "*"}) == "select * from t"


def test_escape_unsupported_type_raises():
    with pytest.raises(ProgrammingError, match="bytes"):
        apply_parameters("select %(b)s", {"b": b"raw"})


# --- connect() --------------------------------------------------------------


def test_connect_with_username_and_password():
    conn = connect(host="host.example", port=8000, scheme="http", path="default", user="u", password="p")
    conf = conn.env._conf()
    assert conf.host == "http://host.example:8000/default/api"
    assert (conf.username, conf.password) == ("u", "p")
    assert "X-Api-Key" not in conf.api_key


def test_connect_with_password_only_uses_it_as_api_key():
    key = "tpk_abcdefghijkl_secret"
    conn = connect(host="host.example", port=8000, scheme="http", password=key, path="default")
    conf = conn.env._conf()
    assert conf.host == "http://host.example:8000/default/api"
    assert conf.api_key["X-Api-Key"] == key
    assert not conf.username


def test_connect_without_a_path_uses_the_default_workspace():
    conn = connect(host="host.example", user="u", password="p")
    assert conn.env._conf().host == "https://host.example:443/default/api"


def test_connect_scheme_override_from_environment(monkeypatch):
    monkeypatch.setenv("TIMEPLUS_SQLALCHEMY_SCHEMA", "http")
    conn = connect(host="host.example", path="default", user="u", password="p")
    assert conn.env._conf().host == "http://host.example:443/default/api"


# --- Connection -------------------------------------------------------------


@pytest.fixture
def conn():
    return connect(host="host.example", path="default", user="u", password="p")


def test_connection_close_closes_its_cursors(conn):
    cursor = conn.cursor()
    conn.close()
    assert conn.closed and cursor.closed


def test_closed_connection_rejects_use(conn):
    conn.close()
    for call in (conn.cursor, conn.commit, conn.rollback, conn.close):
        with pytest.raises(Error, match="Connection already closed"):
            call()


def test_commit_and_rollback_are_no_ops(conn):
    assert conn.commit() is None
    assert conn.rollback() is None


def test_connection_as_context_manager_yields_a_cursor_and_closes(conn):
    with conn as cursor:
        assert isinstance(cursor, Cursor)
    assert conn.closed


# --- Cursor -----------------------------------------------------------------


@pytest.fixture
def run(env, api):
    """Execute `sql` on a cursor whose server replies with `body`."""

    def execute(sql, body, parameters=None, query_type="SELECT", is_streaming=False):
        analysis = mock.Mock(is_streaming=is_streaming, query_type=query_type)
        api(QUERIES, "v1beta2_sqlanalyze_post", return_value=analysis)
        post = api(QUERIES, "v1beta2_queries_post", return_value=body)
        cursor = Cursor(env)
        result = cursor.execute(sql, parameters)
        assert result is cursor
        return cursor, post

    return execute


@pytest.fixture
def select_body(sse):
    return sse(
        (
            "query",
            '{"id": "q1", "result": {"header": [{"name": "a", "type": "int32"}, {"name": "b", "type": "string"}]}}',
        ),
        ("message", '[[1, "x"], [2, "y"]]'),
        ("metrics", '{"count": 2}'),
        ("message", '[[3, "z"]]'),
    )


def test_fetch_before_execute_is_an_error(env):
    cursor = Cursor(env)
    for call in (cursor.fetchone, cursor.fetchall, cursor.fetchmany):
        with pytest.raises(Error, match="Called before `execute`"):
            call()


def test_execute_select_description_and_rows(run, select_body):
    cursor, post = run("select a, b from table(s)", select_body)
    assert post.call_args[0][0].sql == "select a, b from table(s)"
    assert [(d[0], d[1]) for d in cursor.description] == [("a", "int32"), ("b", "string")]
    assert all(len(d) == 7 for d in cursor.description)
    rows = cursor.fetchall()
    assert [tuple(r) for r in rows] == [(1, "x"), (2, "y"), (3, "z")]
    assert (rows[0].a, rows[0].b) == (1, "x")


def test_execute_applies_parameters(run, select_body):
    _, post = run("select a, b from table(s) where b = %(b)s", select_body, {"b": "x"})
    assert post.call_args[0][0].sql == "select a, b from table(s) where b = 'x'"


def test_fetchone_then_none_at_the_end(run, select_body):
    cursor, _ = run("select a, b from table(s)", select_body)
    assert [tuple(cursor.fetchone()) for _ in range(3)] == [(1, "x"), (2, "y"), (3, "z")]
    assert cursor.fetchone() is None


def test_fetchmany_uses_size_then_arraysize(run, select_body):
    cursor, _ = run("select a, b from table(s)", select_body)
    assert len(cursor.fetchmany(2)) == 2
    assert len(cursor.fetchmany()) == 1  # arraysize defaults to 1
    assert cursor.fetchmany() == []


def test_cursor_is_iterable(run, select_body):
    cursor, _ = run("select a, b from table(s)", select_body)
    assert [row.a for row in cursor] == [1, 2, 3]


def test_rowcount_does_not_consume_the_rows(run, select_body):
    cursor, _ = run("select a, b from table(s)", select_body)
    assert cursor.rowcount == 3
    assert len(cursor.fetchall()) == 3


def test_column_names_that_are_not_identifiers(run, sse):
    body = sse(
        (
            "query",
            '{"id": "q1", "result": {"header": ['
            '{"name": "_tp_time", "type": "datetime64"}, {"name": "count()", "type": "uint64"}]}}',
        ),
        ("message", '[["2026-12-01", 5]]'),
    )
    cursor, _ = run("select _tp_time, count() from table(s)", body)
    assert [d[0] for d in cursor.description] == ["_tp_time", "count()"]
    assert tuple(cursor.fetchone()) == ("2026-12-01", 5)


def test_execute_statement_with_no_result_set(run):
    cursor, _ = run("create stream s (a int32)", [], query_type="CREATE")
    assert cursor.description is None
    assert cursor.rowcount == -1
    assert cursor.fetchall() == []
    assert cursor.fetchone() is None
    cursor.close()  # nothing to cancel; must not raise


def test_close_cancels_the_running_query(run, select_body, api):
    cursor, _ = run("select a, b from s", select_body, is_streaming=True)
    cancel = api(QUERIES, "v1beta2_queries_id_cancel_post")
    cursor.close()
    cancel.assert_called_once_with(id="q1")
    with pytest.raises(Error, match="Cursor already closed"):
        cursor.fetchall()


def test_execute_with_an_api_key_runs_without_analyze(env, api, select_body, http_error):
    # an API key may run SQL but may not call the analyze endpoint
    forbidden = http_error(403, b'{"code":403,"message":"this endpoint is outside the api key\'s scope"}')
    api(QUERIES, "v1beta2_sqlanalyze_post", side_effect=forbidden)
    post = api(QUERIES, "v1beta2_queries_post", return_value=select_body)
    cursor = Cursor(env).execute("select a, b from table(s)")
    assert post.call_args[0][0].sql == "select a, b from table(s)"
    assert [tuple(r) for r in cursor.fetchall()] == [(1, "x"), (2, "y"), (3, "z")]


def test_execute_forbidden_query_still_fails(env, api, http_error):
    # 403 from the query itself (for example DDL with a query-scope key) is a real error
    api(QUERIES, "v1beta2_sqlanalyze_post", side_effect=http_error(403, b"{}"))
    api(QUERIES, "v1beta2_queries_post", side_effect=http_error(403, b'{"message":"query scope"}'))
    with pytest.raises(DatabaseError, match="403"):
        Cursor(env).execute("create stream s (a int32)")


def test_analyze_errors_other_than_forbidden_fail(env, api, http_error):
    api(QUERIES, "v1beta2_sqlanalyze_post", side_effect=http_error(400, b'{"message":"syntax"}'))
    post = api(QUERIES, "v1beta2_queries_post")
    with pytest.raises(DatabaseError, match="400"):
        Cursor(env).execute("selec 1")
    post.assert_not_called()


def test_execute_failure_raises_database_error(env):
    error = ApiException(status=400, reason="Bad Request")
    with mock.patch.object(Query, "analyze", side_effect=error):
        with pytest.raises(DatabaseError, match="Bad Request") as raised:
            Cursor(env).execute("create stream")
    assert raised.value.__cause__ is error


def test_executemany_is_not_supported(env):
    with pytest.raises(Error, match="not supported"):
        Cursor(env).executemany("insert into s values (%(a)s)", [{"a": 1}])
