# swagger_client.MiscApi

All URIs are relative to *http://localhost:8000/default/api*

Method | HTTP request | Description
------------- | ------------- | -------------
[**info_get**](MiscApi.md#info_get) | **GET** /info | get the version information


# **info_get**
> Info info_get()

get the version information

Get the version information of all Timeplus components. If any component is not available, the `version` of the component will be `unknown`. If timeplusd is not available, the status code will be `503`.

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
api_instance = swagger_client.MiscApi(swagger_client.ApiClient(configuration))

try:
    # get the version information
    api_response = api_instance.info_get()
    pprint(api_response)
except ApiException as e:
    print("Exception when calling MiscApi->info_get: %s\n" % e)
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**Info**](Info.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

