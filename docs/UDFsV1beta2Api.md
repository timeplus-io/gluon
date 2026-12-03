# swagger_client.UDFsV1beta2Api

All URIs are relative to *http://localhost:8000/default/api*

Method | HTTP request | Description
------------- | ------------- | -------------
[**v1beta2_udfs_get**](UDFsV1beta2Api.md#v1beta2_udfs_get) | **GET** /v1beta2/udfs | list user-defined functions
[**v1beta2_udfs_name_delete**](UDFsV1beta2Api.md#v1beta2_udfs_name_delete) | **DELETE** /v1beta2/udfs/{name} | delete an user-defined function
[**v1beta2_udfs_name_get**](UDFsV1beta2Api.md#v1beta2_udfs_name_get) | **GET** /v1beta2/udfs/{name} | get an user-defined function


# **v1beta2_udfs_get**
> list[UDF] v1beta2_udfs_get()

list user-defined functions

Get all user-defined functions.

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
api_instance = swagger_client.UDFsV1beta2Api(swagger_client.ApiClient(configuration))

try:
    # list user-defined functions
    api_response = api_instance.v1beta2_udfs_get()
    pprint(api_response)
except ApiException as e:
    print("Exception when calling UDFsV1beta2Api->v1beta2_udfs_get: %s\n" % e)
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**list[UDF]**](UDF.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_udfs_name_delete**
> v1beta2_udfs_name_delete(name)

delete an user-defined function

Delete the user-defined function with the given name.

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
api_instance = swagger_client.UDFsV1beta2Api(swagger_client.ApiClient(configuration))
name = 'name_example' # str | user-defined function name

try:
    # delete an user-defined function
    api_instance.v1beta2_udfs_name_delete(name)
except ApiException as e:
    print("Exception when calling UDFsV1beta2Api->v1beta2_udfs_name_delete: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **name** | **str**| user-defined function name | 

### Return type

void (empty response body)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_udfs_name_get**
> UDF v1beta2_udfs_name_get(name)

get an user-defined function

get the user-defined function with the given name.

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
api_instance = swagger_client.UDFsV1beta2Api(swagger_client.ApiClient(configuration))
name = 'name_example' # str | user-defined function name

try:
    # get an user-defined function
    api_response = api_instance.v1beta2_udfs_name_get(name)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling UDFsV1beta2Api->v1beta2_udfs_name_get: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **name** | **str**| user-defined function name | 

### Return type

[**UDF**](UDF.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

