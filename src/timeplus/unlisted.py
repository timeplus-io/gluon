"""
unlisted
REST endpoints the server may serve but the API spec no longer lists.

The generated client only has methods for the endpoints in spec/swagger.yaml.
The current spec drops some endpoints that existing wrappers were built on
(creating a stream, view, external stream or schema, and listing alerts).
Those wrappers call the endpoint through here, so they keep working against a
server that still serves it; a server that does not answers with the router's
404, which the wrappers turn into `EndpointNotFoundError`.

New code should run SQL instead, see "What to wrap" in CONTRIBUTING.md.
:copyright: (c) 2022 by Timeplus
:license: Apache2, see LICENSE for more details.
"""

AUTH_SETTINGS = ["ApiKeyAuth", "BasicAuth", "BearerAuth"]


def call_endpoint(api_client, method, path, body=None, response_type="object"):
    """Call `path` (relative to the workspace API root) and return the decoded response.

    Parameters:
    api_client: swagger_client.ApiClient - the client of the calling wrapper.
    method: String - HTTP method.
    path: String - for example "/v1beta2/streams".
    body: Dict - JSON request body.
    response_type: String - generated model name to decode into, or "object" for plain JSON.
    """
    return api_client.call_api(
        path,
        method,
        header_params={
            "Accept": "application/json",
            "Content-Type": "application/json",
        },
        body=body,
        response_type=response_type,
        auth_settings=AUTH_SETTINGS,
        _return_http_data_only=True,
    )
