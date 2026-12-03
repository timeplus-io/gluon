from unittest import mock

import pytest

import swagger_client
from swagger_client.rest import ApiException
from timeplus import Schema
from timeplus.error import TimeplusAPIError

SCHEMAS = swagger_client.SchemasV1beta2Api


@pytest.mark.parametrize("missing", ["name", "type", "content"])
def test_create_requires_name_type_and_content(env, missing):
    values = {"name": "s", "type": "Protobuf", "content": "syntax"}
    values[missing] = None
    schema = Schema(env).name(values["name"]).type(values["type"]).content(values["content"])
    with pytest.raises(ApiException):
        schema.create()


def test_create_sends_the_schema(env, api, endpoint):
    post = endpoint("POST", "/v1beta2/schemas", return_value="created")
    schema = Schema(env).name("s").type("Protobuf").content("syntax")
    assert schema.create() is schema
    post.assert_called_once_with({"name": "s", "type": "Protobuf", "content": "syntax"})


def test_list_exist_get_delete(env, api):
    listed = [mock.Mock()]
    listed[0].name = "s"
    api(SCHEMAS, "v1beta2_schemas_get", return_value=listed)
    assert Schema(env).list() is listed
    assert Schema(env).name("s").exist()
    assert not Schema(env).name("missing").exist()

    api(SCHEMAS, "v1beta2_schemas_name_get", return_value="meta")
    assert Schema(env).name("s").get().metadata() == "meta"

    delete = api(SCHEMAS, "v1beta2_schemas_name_delete")
    Schema(env).name("s").delete()
    delete.assert_called_once_with("s")


def test_get_missing_schema_raises_timeplus_api_error(env, api, http_error):
    api(SCHEMAS, "v1beta2_schemas_name_get", side_effect=http_error(404, b"{}"))
    with pytest.raises(TimeplusAPIError):
        Schema(env).name("missing").get()
