import pytest

import swagger_client
import timeplus
from timeplus import Alert, ExternalStream, Schema, Stream, View
from timeplus.error import EndpointNotFoundError, TimeplusAPIError

ROUTER_404 = b"404 page not found\n"


def test_alert_list_on_server_without_the_route(env, http_error, api, endpoint):
    endpoint("GET", "/v1beta2/alerts", side_effect=http_error(404, ROUTER_404))
    with pytest.raises(EndpointNotFoundError) as raised:
        Alert(env).list()
    assert raised.value.status == 404
    assert "listing alerts is not supported by this Timeplus server" in str(raised.value)
    # still an ApiException, so existing handlers keep working
    assert isinstance(raised.value, swagger_client.rest.ApiException)


def test_schema_create_on_server_without_the_route(env, http_error, api, endpoint):
    endpoint("POST", "/v1beta2/schemas", side_effect=http_error(404, ROUTER_404))
    with pytest.raises(EndpointNotFoundError, match="creating a schema is not supported"):
        Schema(env).name("s").type("Protobuf").content("syntax").create()


def test_external_stream_create_on_server_without_the_route(env, http_error, api, endpoint):
    endpoint("POST", "/v1beta2/external_streams",
        side_effect=http_error(404, b"404 page not found"),
    )
    with pytest.raises(EndpointNotFoundError, match="creating an external stream"):
        ExternalStream(env).name("e").add_column("raw", "string").add_settings("type", "kafka").create()


def test_stream_and_view_create_on_server_without_the_route(env, http_error, endpoint):
    # the spec no longer lists these; a server that drops them answers with the router's 404
    endpoint("POST", "/v1beta2/streams", side_effect=http_error(404, ROUTER_404))
    with pytest.raises(EndpointNotFoundError, match="creating a stream through the REST API"):
        Stream(env).name("s").column("a", "integer").create()
    endpoint("POST", "/v1beta2/views", side_effect=http_error(404, ROUTER_404))
    with pytest.raises(EndpointNotFoundError, match="creating a view through the REST API"):
        View(env).name("v").query("select 1").create()


def test_api_level_404_is_not_rewritten(env, http_error, api, endpoint):
    error = http_error(404, b'{"code": 404, "message": "no such schema"}')
    endpoint("POST", "/v1beta2/schemas", side_effect=error)
    with pytest.raises(swagger_client.rest.ApiException) as raised:
        Schema(env).name("s").type("Protobuf").content("syntax").create()
    assert not isinstance(raised.value, EndpointNotFoundError)


def test_other_statuses_are_not_rewritten(env, http_error, api, endpoint):
    endpoint("POST", "/v1beta2/schemas", side_effect=http_error(500, ROUTER_404))
    with pytest.raises(swagger_client.rest.ApiException) as raised:
        Schema(env).name("s").type("Protobuf").content("syntax").create()
    assert not isinstance(raised.value, EndpointNotFoundError)


def test_pep249_exception_hierarchy():
    assert issubclass(timeplus.DatabaseError, timeplus.Error)
    assert issubclass(timeplus.InterfaceError, timeplus.Error)
    for name in ("InternalError", "OperationalError", "ProgrammingError", "IntegrityError", "DataError"):
        assert issubclass(getattr(timeplus, name), timeplus.DatabaseError)


def test_pep249_module_globals():
    assert (timeplus.apilevel, timeplus.threadsafety, timeplus.paramstyle) == ("2.0", 2, "pyformat")


def test_timeplus_api_error_is_an_exception():
    assert issubclass(TimeplusAPIError, Exception)
