# swagger_client.DatabasesV1beta2Api

All URIs are relative to *http://localhost:8000/default/api*

Method | HTTP request | Description
------------- | ------------- | -------------
[**v1beta2_databases_get**](DatabasesV1beta2Api.md#v1beta2_databases_get) | **GET** /v1beta2/databases | list databases


# **v1beta2_databases_get**
> list[Database] v1beta2_databases_get()

list databases

Get all databases.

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
api_instance = swagger_client.DatabasesV1beta2Api(swagger_client.ApiClient(configuration))

try:
    # list databases
    api_response = api_instance.v1beta2_databases_get()
    pprint(api_response)
except ApiException as e:
    print("Exception when calling DatabasesV1beta2Api->v1beta2_databases_get: %s\n" % e)
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**list[Database]**](Database.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

