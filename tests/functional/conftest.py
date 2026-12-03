"""Fixtures for the functional tests, which run against a deployed Timeplus.

Set TIMEPLUS_HOST, TIMEPLUS_WORKSPACE and either TIMEPLUS_API_KEY or
TIMEPLUS_USERNAME + TIMEPLUS_PASSWORD (see CONTRIBUTING.md). Without
TIMEPLUS_HOST every test here is skipped.
"""

import pytest
import os
import time
from urllib.parse import urlparse
from timeplus.dbapi import connect

from timeplus import Environment
from timeplus import Stream
from timeplus.error import EndpointNotFoundError, TimeplusAPIError
from sqlalchemy import create_engine, text, select, MetaData, Table
from sqlalchemy.engine import URL
from sqlalchemy.dialects import registry

registry.register("timeplus", "timeplus.sqlalchemy", "TimeplusDialect")

time_wait = 5

FUNCTIONAL_DIR = os.path.dirname(os.path.abspath(__file__))


def pytest_collection_modifyitems(config, items):
    """Skip the functional tests when no server is configured."""
    if os.environ.get("TIMEPLUS_HOST"):
        return
    skip = pytest.mark.skip(reason="functional test: set TIMEPLUS_HOST to run against a Timeplus server")
    for item in items:
        if str(item.fspath).startswith(FUNCTIONAL_DIR):
            item.add_marker(skip)


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_call(item):
    """Skip, rather than fail, a test whose API the server does not serve."""
    outcome = yield
    excinfo = outcome.excinfo
    if excinfo and issubclass(excinfo[0], EndpointNotFoundError):
        outcome.force_exception(pytest.skip.Exception(excinfo[1].reason))


@pytest.fixture(scope='session')
def test_environment():
    api_key = os.environ.get("TIMEPLUS_API_KEY")
    api_address = os.environ.get("TIMEPLUS_HOST")
    workspace = os.environ.get("TIMEPLUS_WORKSPACE")
    username = os.environ.get("TIMEPLUS_USERNAME")
    password = os.environ.get("TIMEPLUS_PASSWORD")

    print(f"api address:{api_address}, workspace:{workspace}")

    env = Environment().address(api_address)
    if workspace:
        env.workspace(workspace)

    if api_key is not None:
        env.apikey(api_key)
    
    if username is not None:
        env.username(username)

    if password is not None:
        env.password(password)

    return env


@pytest.fixture(scope='session')
def test_stream(test_environment):
    stream_name = "test_stream"

    # Create a new stream instance with the given name
    stream = Stream(env=test_environment).name(stream_name)

    try:
        stream.delete()
    except Exception:
        pass

    time.sleep(time_wait)

    replication_number = os.environ.get("TIMEPLUS_REPLICATION_NUMBER", "1")

    # Create a new stream
    stream = (
        Stream(env=test_environment)
        .name(stream_name)
        .column("time", "integer")
        .column("data", "string")
        .replication_factor(int(replication_number))
        .shards(3)
        .create()
    )

    time.sleep(time_wait)

    # ingest four rows for test
    value = [["time", "data"], [[0, "abcd"],[1, "abcd"],[2, "abcd"],[3, "abcd"]]]
    stream.ingest(*value)

    # wait ingest done
    time.sleep(time_wait) 
    # Provide the stream to the test
    yield stream

    stream.delete()


@pytest.fixture(scope='session')
def test_stream_raw(test_environment):
    stream_name = "test_stream_raw"

    # Create a new stream instance with the given name
    stream = Stream(env=test_environment).name(stream_name)

    try:
        stream.delete()
    except Exception:
        pass

    time.sleep(time_wait)

    replication_number = os.environ.get("TIMEPLUS_REPLICATION_NUMBER", "1")

    # Create a new stream
    stream = (
        Stream(env=test_environment)
        .name(stream_name)
        .column("raw", "string")
        .replication_factor(int(replication_number))
        .shards(3)
        .create()
    )

    time.sleep(time_wait)
    # Provide the stream to the test
    yield stream

    stream.delete()


@pytest.fixture
def engine():
    api_key = os.environ.get("TIMEPLUS_API_KEY")
    username = os.environ.get("TIMEPLUS_USERNAME")
    password = os.environ.get("TIMEPLUS_PASSWORD")
    api_address = os.environ.get("TIMEPLUS_HOST")
    parsed_url = urlparse(api_address)

    workspace = os.environ.get("TIMEPLUS_WORKSPACE") or "default"

    schema = parsed_url.scheme
    host = parsed_url.hostname
    port = parsed_url.port

    if schema == "https" and port is None:
        port = 443

    if schema == "http" and port is None:
        port = 80

    if schema == "http":
        # the dialect assumes https; this switches the DB API connection to http
        os.environ.setdefault("TIMEPLUS_SQLALCHEMY_SCHEMA", "http")

    # URL.create escapes special characters in the password (such as @ and +),
    # which a hand-built "timeplus://user:password@host" string would not
    if api_key is not None:
        url = URL.create("timeplus", password=api_key, host=host, port=port, database=workspace)
    else:
        url = URL.create(
            "timeplus", username=username, password=password, host=host, port=port, database=workspace
        )
    return create_engine(url)


@pytest.fixture
def conn():
    api_key = os.environ.get("TIMEPLUS_API_KEY")
    username = os.environ.get("TIMEPLUS_USERNAME")
    password = os.environ.get("TIMEPLUS_PASSWORD")
    api_address = os.environ.get("TIMEPLUS_HOST")
    parsed_url = urlparse(api_address)

    schema = parsed_url.scheme
    host = parsed_url.hostname
    port = parsed_url.port

    if schema == "https" and port is None:
        port = 443

    if schema == "http" and port is None:
        port = 80

    workspace = os.environ.get("TIMEPLUS_WORKSPACE")

    if api_key is not None:
        conn = connect(host=host, port=port, scheme=schema, password=api_key, path=workspace)
        return conn
    else:
        conn = connect(host=host, port=port, scheme=schema, user= username, password=password, path=workspace)
        return conn

@pytest.fixture
def wait_until():
    """Poll until `check()` is true. A resource may take a moment to show up in a list after it is created."""

    def wait(check, timeout=20, interval=1):
        deadline = time.time() + timeout
        while not check():
            if time.time() > deadline:
                return False
            time.sleep(interval)
        return True

    return wait
