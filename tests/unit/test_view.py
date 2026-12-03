from unittest import mock

import pytest

import swagger_client
from swagger_client.rest import ApiException
from timeplus import View
from timeplus.error import TimeplusAPIError

VIEWS = swagger_client.ViewsV1beta2Api


def test_create_requires_name_and_query(env):
    with pytest.raises(ApiException):
        View(env).name("v").create()
    with pytest.raises(ApiException):
        View(env).query("select 1").create()


def test_create_plain_view_sends_name_and_query_only(env, api, endpoint):
    post = endpoint("POST", "/v1beta2/views", return_value="created")
    view = View(env).name("v").query("select 1")
    assert view.create() is view
    post.assert_called_once_with({"name": "v", "query": "select 1"})
    assert view.metadata() == "created"


def test_create_materialized_view_with_target_and_description(env, api, endpoint):
    post = endpoint("POST", "/v1beta2/views")
    View(env).name("mv").query("select 1").materialized(True).target_stream("t").description("d").create()
    post.assert_called_once_with(
        {"name": "mv", "query": "select 1", "materialized": True, "target_stream": "t", "description": "d"}
    )


def test_create_propagates_api_errors(env, api, http_error, endpoint):
    endpoint("POST", "/v1beta2/views", side_effect=http_error(500, b"no target"))
    with pytest.raises(ApiException):
        View(env).name("v").query("select 1").create()


def test_list_exist_get_delete(env, api):
    listed = [mock.Mock()]
    listed[0].name = "v"
    api(VIEWS, "v1beta2_views_get", return_value=listed)
    assert View(env).list() is listed
    assert View(env).name("v").exist()
    assert not View(env).name("missing").exist()

    get = api(VIEWS, "v1beta2_views_name_get", return_value="meta")
    assert View(env).name("v").get().metadata() == "meta"
    get.assert_called_once_with("v")

    delete = api(VIEWS, "v1beta2_views_name_delete")
    View(env).name("v").delete()
    delete.assert_called_once_with("v")


def test_get_missing_view_raises_timeplus_api_error(env, api, http_error):
    api(VIEWS, "v1beta2_views_name_get", side_effect=http_error(404, b"{}"))
    with pytest.raises(TimeplusAPIError, match="no such view"):
        View(env).name("missing").get()
