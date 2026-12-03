from unittest import mock

import pytest

import swagger_client
from swagger_client.rest import ApiException
from timeplus import ExternalStream
from timeplus.error import TimeplusAPIError

EXTERNAL = swagger_client.ExternalStreamsV1beta2Api


def complete(env):
    return ExternalStream(env).name("e").add_column("raw", "string").add_settings("type", "kafka")


def test_create_requires_columns_settings_and_name(env):
    with pytest.raises(ApiException):
        ExternalStream(env).name("e").add_settings("type", "kafka").create()
    with pytest.raises(ApiException):
        ExternalStream(env).name("e").add_column("raw", "string").create()
    with pytest.raises(ApiException):
        ExternalStream(env).add_column("raw", "string").add_settings("type", "kafka").create()


def test_create_sends_columns_settings_and_description(env, api, endpoint):
    post = endpoint("POST", "/v1beta2/external_streams", return_value="created")
    stream = complete(env).add_settings("topic", "t").description("d")
    assert stream.create() is stream
    post.assert_called_once_with(
        {
            "name": "e",
            "columns": [{"name": "raw", "type": "string"}],
            "description": "d",
            "settings": [{"key": "type", "value": "kafka"}, {"key": "topic", "value": "t"}],
        }
    )


def test_list_exist_get_delete(env, api):
    listed = [mock.Mock()]
    listed[0].name = "e"
    api(EXTERNAL, "v1beta2_external_streams_get", return_value=listed)
    assert ExternalStream(env).list() is listed
    assert ExternalStream(env).name("e").exist()
    assert not ExternalStream(env).name("missing").exist()

    api(EXTERNAL, "v1beta2_external_streams_name_get", return_value="meta")
    assert ExternalStream(env).name("e").get().metadata() == "meta"

    delete = api(EXTERNAL, "v1beta2_external_streams_name_delete")
    ExternalStream(env).name("e").delete()
    delete.assert_called_once_with("e")


def test_get_missing_raises_timeplus_api_error(env, api, http_error):
    api(EXTERNAL, "v1beta2_external_streams_name_get", side_effect=http_error(404, b"{}"))
    with pytest.raises(TimeplusAPIError, match="no such stream"):
        ExternalStream(env).name("missing").get()
