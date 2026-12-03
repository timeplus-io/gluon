"""Wrappers that only read: UDF, Dashboard, Topology, Alert."""

import pytest

import swagger_client
from swagger_client.rest import ApiException
from timeplus import UDF, Alert, Dashboard, Topology

CASES = [
    (UDF, "list", swagger_client.UDFsV1beta2Api, "v1beta2_udfs_get"),
    (Dashboard, "list", swagger_client.DashboardsV1beta2Api, "v1beta2_dashboards_get"),
    (Topology, "get", swagger_client.TopologyV1beta2Api, "v1beta2_topology_get"),
]
IDS = [case[0].__name__ for case in CASES]


@pytest.mark.parametrize("wrapper, method, api_class, api_method", CASES, ids=IDS)
def test_returns_the_api_response(env, api, wrapper, method, api_class, api_method):
    response = object()
    call = api(api_class, api_method, return_value=response)
    assert getattr(wrapper(env), method)() is response
    call.assert_called_once_with()


@pytest.mark.parametrize("wrapper, method, api_class, api_method", CASES, ids=IDS)
def test_propagates_api_errors(env, api, http_error, wrapper, method, api_class, api_method):
    api(api_class, api_method, side_effect=http_error(500, b'{"message": "boom"}'))
    with pytest.raises(ApiException) as raised:
        getattr(wrapper(env), method)()
    assert raised.value.status == 500


def test_alert_list_returns_the_api_response(env, endpoint):
    # the spec no longer lists the alert endpoints; the wrapper calls the path directly
    alerts = [{"id": "a1"}]
    call = endpoint("GET", "/v1beta2/alerts", return_value=alerts)
    assert Alert(env).list() is alerts
    call.assert_called_once_with()


def test_alert_list_propagates_api_errors(env, endpoint, http_error):
    endpoint("GET", "/v1beta2/alerts", side_effect=http_error(500, b'{"message": "boom"}'))
    with pytest.raises(ApiException) as raised:
        Alert(env).list()
    assert raised.value.status == 500
