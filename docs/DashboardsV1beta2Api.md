# swagger_client.DashboardsV1beta2Api

All URIs are relative to *http://localhost:8000/default/api*

Method | HTTP request | Description
------------- | ------------- | -------------
[**v1beta2_dashboards_get**](DashboardsV1beta2Api.md#v1beta2_dashboards_get) | **GET** /v1beta2/dashboards | list dashboards
[**v1beta2_dashboards_id_delete**](DashboardsV1beta2Api.md#v1beta2_dashboards_id_delete) | **DELETE** /v1beta2/dashboards/{id} | delete a dashboard
[**v1beta2_dashboards_id_get**](DashboardsV1beta2Api.md#v1beta2_dashboards_id_get) | **GET** /v1beta2/dashboards/{id} | get a dashboard
[**v1beta2_dashboards_id_put**](DashboardsV1beta2Api.md#v1beta2_dashboards_id_put) | **PUT** /v1beta2/dashboards/{id} | update a dashboard
[**v1beta2_dashboards_post**](DashboardsV1beta2Api.md#v1beta2_dashboards_post) | **POST** /v1beta2/dashboards | create a dashboard


# **v1beta2_dashboards_get**
> list[DashboardDashboard] v1beta2_dashboards_get()

list dashboards

Get all dashboards.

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
api_instance = swagger_client.DashboardsV1beta2Api(swagger_client.ApiClient(configuration))

try:
    # list dashboards
    api_response = api_instance.v1beta2_dashboards_get()
    pprint(api_response)
except ApiException as e:
    print("Exception when calling DashboardsV1beta2Api->v1beta2_dashboards_get: %s\n" % e)
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**list[DashboardDashboard]**](DashboardDashboard.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_dashboards_id_delete**
> v1beta2_dashboards_id_delete(id)

delete a dashboard

Delete the dashboard with the given ID.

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
api_instance = swagger_client.DashboardsV1beta2Api(swagger_client.ApiClient(configuration))
id = 'id_example' # str | dashboard ID

try:
    # delete a dashboard
    api_instance.v1beta2_dashboards_id_delete(id)
except ApiException as e:
    print("Exception when calling DashboardsV1beta2Api->v1beta2_dashboards_id_delete: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| dashboard ID | 

### Return type

void (empty response body)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_dashboards_id_get**
> DashboardDashboard v1beta2_dashboards_id_get(id)

get a dashboard

get a dashboard.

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
api_instance = swagger_client.DashboardsV1beta2Api(swagger_client.ApiClient(configuration))
id = 'id_example' # str | dashboard ID

try:
    # get a dashboard
    api_response = api_instance.v1beta2_dashboards_id_get(id)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling DashboardsV1beta2Api->v1beta2_dashboards_id_get: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| dashboard ID | 

### Return type

[**DashboardDashboard**](DashboardDashboard.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_dashboards_id_put**
> DashboardDashboard v1beta2_dashboards_id_put(id, source)

update a dashboard

Update the specific dashboard with the given ID.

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
api_instance = swagger_client.DashboardsV1beta2Api(swagger_client.ApiClient(configuration))
id = 'id_example' # str | dashboard ID
source = swagger_client.UpdateDashboardRequest() # UpdateDashboardRequest | update dashboard request parameters

try:
    # update a dashboard
    api_response = api_instance.v1beta2_dashboards_id_put(id, source)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling DashboardsV1beta2Api->v1beta2_dashboards_id_put: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| dashboard ID | 
 **source** | [**UpdateDashboardRequest**](UpdateDashboardRequest.md)| update dashboard request parameters | 

### Return type

[**DashboardDashboard**](DashboardDashboard.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_dashboards_post**
> DashboardDashboard v1beta2_dashboards_post(dashboard)

create a dashboard

Create a dashboard.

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
api_instance = swagger_client.DashboardsV1beta2Api(swagger_client.ApiClient(configuration))
dashboard = swagger_client.CreateDashboardRequest() # CreateDashboardRequest | dashboard request parameters

try:
    # create a dashboard
    api_response = api_instance.v1beta2_dashboards_post(dashboard)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling DashboardsV1beta2Api->v1beta2_dashboards_post: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **dashboard** | [**CreateDashboardRequest**](CreateDashboardRequest.md)| dashboard request parameters | 

### Return type

[**DashboardDashboard**](DashboardDashboard.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

