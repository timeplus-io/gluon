# swagger_client.TopologyV1beta2Api

All URIs are relative to *http://localhost:8000/default/api*

Method | HTTP request | Description
------------- | ------------- | -------------
[**v1beta2_topology_get**](TopologyV1beta2Api.md#v1beta2_topology_get) | **GET** /v1beta2/topology | get topology graph


# **v1beta2_topology_get**
> Graph v1beta2_topology_get(db=db, extra_resources=extra_resources)

get topology graph

Get topology graph of all existings resources in a specific database.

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
api_instance = swagger_client.TopologyV1beta2Api(swagger_client.ApiClient(configuration))
db = 'db_example' # str | database (optional)
extra_resources = ['extra_resources_example'] # list[str] | supported resource type: `dashboard`, `schema`, `udf` (optional)

try:
    # get topology graph
    api_response = api_instance.v1beta2_topology_get(db=db, extra_resources=extra_resources)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling TopologyV1beta2Api->v1beta2_topology_get: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **db** | **str**| database | [optional] 
 **extra_resources** | [**list[str]**](str.md)| supported resource type: &#x60;dashboard&#x60;, &#x60;schema&#x60;, &#x60;udf&#x60; | [optional] 

### Return type

[**Graph**](Graph.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

