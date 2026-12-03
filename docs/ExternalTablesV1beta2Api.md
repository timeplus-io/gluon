# swagger_client.ExternalTablesV1beta2Api

All URIs are relative to *http://localhost:8000/default/api*

Method | HTTP request | Description
------------- | ------------- | -------------
[**v1beta2_external_tables_get**](ExternalTablesV1beta2Api.md#v1beta2_external_tables_get) | **GET** /v1beta2/external_tables | list external tables
[**v1beta2_external_tables_name_delete**](ExternalTablesV1beta2Api.md#v1beta2_external_tables_name_delete) | **DELETE** /v1beta2/external_tables/{name} | delete an external table
[**v1beta2_external_tables_name_get**](ExternalTablesV1beta2Api.md#v1beta2_external_tables_name_get) | **GET** /v1beta2/external_tables/{name} | get an external table


# **v1beta2_external_tables_get**
> list[ExternalTable] v1beta2_external_tables_get(db=db)

list external tables

Get all external tables.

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
api_instance = swagger_client.ExternalTablesV1beta2Api(swagger_client.ApiClient(configuration))
db = 'db_example' # str | database (optional)

try:
    # list external tables
    api_response = api_instance.v1beta2_external_tables_get(db=db)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling ExternalTablesV1beta2Api->v1beta2_external_tables_get: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **db** | **str**| database | [optional] 

### Return type

[**list[ExternalTable]**](ExternalTable.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_external_tables_name_delete**
> v1beta2_external_tables_name_delete(name, db=db)

delete an external table

Delete the external table with the given name.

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
api_instance = swagger_client.ExternalTablesV1beta2Api(swagger_client.ApiClient(configuration))
name = 'name_example' # str | external table name
db = 'db_example' # str | database (optional)

try:
    # delete an external table
    api_instance.v1beta2_external_tables_name_delete(name, db=db)
except ApiException as e:
    print("Exception when calling ExternalTablesV1beta2Api->v1beta2_external_tables_name_delete: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **name** | **str**| external table name | 
 **db** | **str**| database | [optional] 

### Return type

void (empty response body)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_external_tables_name_get**
> ExternalTable v1beta2_external_tables_name_get(name, db=db)

get an external table

Get the external table with the given name.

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
api_instance = swagger_client.ExternalTablesV1beta2Api(swagger_client.ApiClient(configuration))
name = 'name_example' # str | external table name
db = 'db_example' # str | database (optional)

try:
    # get an external table
    api_response = api_instance.v1beta2_external_tables_name_get(name, db=db)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling ExternalTablesV1beta2Api->v1beta2_external_tables_name_get: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **name** | **str**| external table name | 
 **db** | **str**| database | [optional] 

### Return type

[**ExternalTable**](ExternalTable.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

