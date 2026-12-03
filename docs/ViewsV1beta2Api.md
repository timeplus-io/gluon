# swagger_client.ViewsV1beta2Api

All URIs are relative to *http://localhost:8000/default/api*

Method | HTTP request | Description
------------- | ------------- | -------------
[**v1beta2_views_get**](ViewsV1beta2Api.md#v1beta2_views_get) | **GET** /v1beta2/views | list views
[**v1beta2_views_name_delete**](ViewsV1beta2Api.md#v1beta2_views_name_delete) | **DELETE** /v1beta2/views/{name} | delete a view
[**v1beta2_views_name_get**](ViewsV1beta2Api.md#v1beta2_views_name_get) | **GET** /v1beta2/views/{name} | get a view


# **v1beta2_views_get**
> list[View] v1beta2_views_get(db=db, view_only=view_only)

list views

Get all views.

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
api_instance = swagger_client.ViewsV1beta2Api(swagger_client.ApiClient(configuration))
db = 'db_example' # str | database (optional)
view_only = true # bool | when true, materialized views are left out of the result (default false) (optional)

try:
    # list views
    api_response = api_instance.v1beta2_views_get(db=db, view_only=view_only)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling ViewsV1beta2Api->v1beta2_views_get: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **db** | **str**| database | [optional] 
 **view_only** | **bool**| when true, materialized views are left out of the result (default false) | [optional] 

### Return type

[**list[View]**](View.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_views_name_delete**
> v1beta2_views_name_delete(name, db=db)

delete a view

Delete the view with the given name.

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
api_instance = swagger_client.ViewsV1beta2Api(swagger_client.ApiClient(configuration))
name = 'name_example' # str | view name
db = 'db_example' # str | database (optional)

try:
    # delete a view
    api_instance.v1beta2_views_name_delete(name, db=db)
except ApiException as e:
    print("Exception when calling ViewsV1beta2Api->v1beta2_views_name_delete: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **name** | **str**| view name | 
 **db** | **str**| database | [optional] 

### Return type

void (empty response body)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_views_name_get**
> View v1beta2_views_name_get(name, db=db)

get a view

Get a view with the given name.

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
api_instance = swagger_client.ViewsV1beta2Api(swagger_client.ApiClient(configuration))
name = 'name_example' # str | view name
db = 'db_example' # str | database (optional)

try:
    # get a view
    api_response = api_instance.v1beta2_views_name_get(name, db=db)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling ViewsV1beta2Api->v1beta2_views_name_get: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **name** | **str**| view name | 
 **db** | **str**| database | [optional] 

### Return type

[**View**](View.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

