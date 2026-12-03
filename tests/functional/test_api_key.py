"""API-key authentication, available from Timeplus Enterprise 3.5.

A key only reaches the query and ingest endpoints, so these tests create and
drop their stream with SQL. They are skipped on a server without API keys.
"""

import json
import os
import time
import uuid
from urllib.parse import urlparse

import pytest
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL

import swagger_client
from swagger_client.rest import ApiException
from timeplus import Environment, Query, Stream, connect

STREAM = "test_api_key_stream"


@pytest.fixture(scope="module")
def api_key(test_environment):
    """A key with every scope, created with the username and password."""
    if not os.environ.get("TIMEPLUS_USERNAME"):
        pytest.skip("creating an API key needs TIMEPLUS_USERNAME and TIMEPLUS_PASSWORD")
    keys = swagger_client.APIKeysV1beta2Api(swagger_client.ApiClient(test_environment._conf()))
    request = swagger_client.CreateAPIKeyRequest(
        name=f"gluon-test-{uuid.uuid4().hex[:8]}", scopes=["ingest", "query", "sql"]
    )
    try:
        created = keys.v1beta2_api_keys_post(request)
    except ApiException as e:
        if e.status == 404:
            pytest.skip("this Timeplus server has no API keys (needs Timeplus Enterprise 3.5 or later)")
        raise
    yield created.key
    keys.v1beta2_api_keys_id_delete(created.id)


@pytest.fixture(scope="module")
def key_env(api_key):
    env = Environment().address(os.environ["TIMEPLUS_HOST"])
    if os.environ.get("TIMEPLUS_WORKSPACE"):
        env.workspace(os.environ["TIMEPLUS_WORKSPACE"])
    return env.apikey(api_key)


@pytest.fixture(scope="module")
def key_conn(api_key):
    url = urlparse(os.environ["TIMEPLUS_HOST"])
    port = url.port or (443 if url.scheme == "https" else 80)
    workspace = os.environ.get("TIMEPLUS_WORKSPACE") or "default"
    return connect(host=url.hostname, port=port, scheme=url.scheme, path=workspace, password=api_key)


def rows_of(query):
    rows = []
    for event in query.result():
        if event.event == "message":
            rows.extend(json.loads(event.data))
    return rows


def test_key_format(api_key):
    assert api_key.startswith("tpk_")


def test_sql_and_ingest_with_a_key(key_env, key_conn):
    key_conn.cursor().execute(f"drop stream if exists {STREAM}")
    time.sleep(3)
    try:
        # DDL through the DB API (sql scope)
        cursor = key_conn.cursor().execute(f"create stream {STREAM} (a int32)")
        assert cursor.description is None
        time.sleep(5)

        # ingest through the REST wrapper (ingest scope)
        Stream(key_env).name(STREAM).ingest(columns=["a"], rows=[[1], [2]])
        time.sleep(5)

        # read back through the DB API ...
        rows = key_conn.cursor().execute(f"select a from table({STREAM})").fetchall()
        assert sorted(row.a for row in rows) == [1, 2]

        # ... and through Query
        query = Query(key_env).sql(f"select a from table({STREAM})").create()
        assert sorted(row[0] for row in rows_of(query)) == [1, 2]

        # a streaming query keeps running until cancelled: get, cancel, delete
        streaming = Query(key_env).sql(f"select a from {STREAM}").create()
        assert streaming.get().id() == streaming.id()
        streaming.cancel()
        streaming.delete()
    finally:
        key_conn.cursor().execute(f"drop stream if exists {STREAM}")


def test_streaming_cursor_closes_with_a_key(key_conn):
    cursor = key_conn.cursor().execute("select 1 as n")
    assert [d[0] for d in cursor.description] == ["n"]
    cursor.close()


def test_sqlalchemy_with_a_key(api_key):
    url = urlparse(os.environ["TIMEPLUS_HOST"])
    port = url.port or (443 if url.scheme == "https" else 80)
    workspace = os.environ.get("TIMEPLUS_WORKSPACE") or "default"
    engine = create_engine(
        URL.create(
            "timeplus", password=api_key, host=url.hostname, port=port, database=workspace, query={"scheme": url.scheme}
        )
    )
    with engine.connect() as conn:
        assert [tuple(row) for row in conn.execute(text("select 1 as n")).fetchall()] == [(1,)]


def test_management_endpoints_reject_a_key(key_env):
    # a key is limited to the query and ingest endpoints
    with pytest.raises(ApiException) as raised:
        Stream(key_env).list()
    assert raised.value.status == 403


def test_bad_key_is_unauthorized():
    env = Environment().address(os.environ["TIMEPLUS_HOST"])
    if os.environ.get("TIMEPLUS_WORKSPACE"):
        env.workspace(os.environ["TIMEPLUS_WORKSPACE"])
    env.apikey("tpk_not_a_real_key")
    with pytest.raises(ApiException) as raised:
        Query(env).sql("select 1").create()
    assert raised.value.status == 401
