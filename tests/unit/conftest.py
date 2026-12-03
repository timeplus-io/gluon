"""Shared fixtures for the unit tests.

Unit tests must run with no Timeplus server and no network at all: the
generated REST client is mocked, and any attempt to open a socket fails.
"""

import socket
from unittest import mock

import pytest

import swagger_client
from timeplus import Environment, unlisted


@pytest.fixture(autouse=True)
def no_network(monkeypatch):
    """Fail loudly if a unit test tries to reach the network."""

    def refuse_connect(self, address, *args, **kwargs):
        raise AssertionError(f"unit test tried to connect to {address!r}")

    def refuse_lookup(host, *args, **kwargs):
        raise AssertionError(f"unit test tried to resolve host {host!r}")

    monkeypatch.setattr(socket.socket, "connect", refuse_connect)
    monkeypatch.setattr(socket.socket, "connect_ex", refuse_connect)
    monkeypatch.setattr(socket, "getaddrinfo", refuse_lookup)


@pytest.fixture
def env():
    return Environment().address("https://example.invalid").workspace("default")


@pytest.fixture
def sse():
    """Build a fake streaming response body, as urllib3 would yield it."""

    def build(*events):
        return [f"event: {name}\ndata: {data}\n\n".encode() for name, data in events]

    return build


@pytest.fixture
def http_error():
    """Build the ApiException the REST client raises for an HTTP error."""

    def build(status, body=b"", reason="Error"):
        response = mock.Mock(status=status, reason=reason, data=body)
        response.getheaders.return_value = {}
        return swagger_client.rest.ApiException(http_resp=response)

    return build


@pytest.fixture
def api(monkeypatch):
    """Replace one method of a generated API class with a mock and return it.

    api(swagger_client.StreamsV1beta2Api, "v1beta2_streams_get", return_value=[...])
    """

    def patch(api_class, method, **kwargs):
        fake = mock.Mock(**kwargs)
        monkeypatch.setattr(api_class, method, fake)
        return fake

    return patch


@pytest.fixture
def endpoint(monkeypatch):
    """Mock an endpoint the wrappers call directly because the spec no longer lists it.

        post = endpoint("POST", "/v1beta2/streams", return_value=...)

    The returned mock is called with the request body (or nothing, if there is none).
    """

    def patch(method, path, **kwargs):
        fake = mock.Mock(**kwargs)

        def call(api_client, called_method, called_path, body=None, response_type="object"):
            assert (called_method, called_path) == (method, path)
            return fake() if body is None else fake(body)

        monkeypatch.setattr(unlisted, "call_endpoint", call)
        return fake

    return patch
