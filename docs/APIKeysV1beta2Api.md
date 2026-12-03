# swagger_client.APIKeysV1beta2Api

All URIs are relative to *http://localhost:8000/default/api*

Method | HTTP request | Description
------------- | ------------- | -------------
[**v1beta2_api_keys_get**](APIKeysV1beta2Api.md#v1beta2_api_keys_get) | **GET** /v1beta2/api_keys | list API keys
[**v1beta2_api_keys_id_delete**](APIKeysV1beta2Api.md#v1beta2_api_keys_id_delete) | **DELETE** /v1beta2/api_keys/{id} | delete an API key
[**v1beta2_api_keys_post**](APIKeysV1beta2Api.md#v1beta2_api_keys_post) | **POST** /v1beta2/api_keys | create an API key


# **v1beta2_api_keys_get**
> list[APIKey] v1beta2_api_keys_get()

list API keys

List the calling user's own API keys. The key itself is never returned.

### Example
```python
from __future__ import print_function
import time
import swagger_client
from swagger_client.rest import ApiException
from pprint import pprint

# Configure HTTP basic authorization: BasicAuth
configuration = swagger_client.Configuration()
configuration.username = 'YOUR_USERNAME'
configuration.password = 'YOUR_PASSWORD'

# create an instance of the API class
api_instance = swagger_client.APIKeysV1beta2Api(swagger_client.ApiClient(configuration))

try:
    # list API keys
    api_response = api_instance.v1beta2_api_keys_get()
    pprint(api_response)
except ApiException as e:
    print("Exception when calling APIKeysV1beta2Api->v1beta2_api_keys_get: %s\n" % e)
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**list[APIKey]**](APIKey.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_api_keys_id_delete**
> v1beta2_api_keys_id_delete(id)

delete an API key

Revoke one of the calling user's own API keys. It stops working at once on this server and within 30 seconds on others.

### Example
```python
from __future__ import print_function
import time
import swagger_client
from swagger_client.rest import ApiException
from pprint import pprint

# Configure HTTP basic authorization: BasicAuth
configuration = swagger_client.Configuration()
configuration.username = 'YOUR_USERNAME'
configuration.password = 'YOUR_PASSWORD'

# create an instance of the API class
api_instance = swagger_client.APIKeysV1beta2Api(swagger_client.ApiClient(configuration))
id = 'id_example' # str | key id

try:
    # delete an API key
    api_instance.v1beta2_api_keys_id_delete(id)
except ApiException as e:
    print("Exception when calling APIKeysV1beta2Api->v1beta2_api_keys_id_delete: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| key id | 

### Return type

void (empty response body)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_api_keys_post**
> CreateAPIKeyResponse v1beta2_api_keys_post(key)

create an API key

Create an API key for the calling user. A request made with the key runs as that user, limited to the key's scopes: `ingest` (POST /streams/{name}/ingest, optionally only the listed streams), `query` (read-only SQL through /queries) and `sql` (any SQL through /queries and /exec). The key is returned once. Send it as `X-Api-Key: <key>` or `Authorization: Bearer <key>`. The key stops working when the user's password changes.

### Example
```python
from __future__ import print_function
import time
import swagger_client
from swagger_client.rest import ApiException
from pprint import pprint

# Configure HTTP basic authorization: BasicAuth
configuration = swagger_client.Configuration()
configuration.username = 'YOUR_USERNAME'
configuration.password = 'YOUR_PASSWORD'

# create an instance of the API class
api_instance = swagger_client.APIKeysV1beta2Api(swagger_client.ApiClient(configuration))
key = swagger_client.CreateAPIKeyRequest() # CreateAPIKeyRequest | key name, scopes, optional stream list and expiry

try:
    # create an API key
    api_response = api_instance.v1beta2_api_keys_post(key)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling APIKeysV1beta2Api->v1beta2_api_keys_post: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **key** | [**CreateAPIKeyRequest**](CreateAPIKeyRequest.md)| key name, scopes, optional stream list and expiry | 

### Return type

[**CreateAPIKeyResponse**](CreateAPIKeyResponse.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

