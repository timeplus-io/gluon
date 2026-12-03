# swagger_client.MaterializedViewsV1beta2Api

All URIs are relative to *http://localhost:8000/default/api*

Method | HTTP request | Description
------------- | ------------- | -------------
[**v1beta2_materialized_views_get**](MaterializedViewsV1beta2Api.md#v1beta2_materialized_views_get) | **GET** /v1beta2/materialized_views | list materialize view
[**v1beta2_materialized_views_name_delete**](MaterializedViewsV1beta2Api.md#v1beta2_materialized_views_name_delete) | **DELETE** /v1beta2/materialized_views/{name} | delete a materialized view
[**v1beta2_materialized_views_name_get**](MaterializedViewsV1beta2Api.md#v1beta2_materialized_views_name_get) | **GET** /v1beta2/materialized_views/{name} | get a materialize view
[**v1beta2_materialized_views_name_pause_post**](MaterializedViewsV1beta2Api.md#v1beta2_materialized_views_name_pause_post) | **POST** /v1beta2/materialized_views/{name}/pause | pause a materialize view
[**v1beta2_materialized_views_name_recover_post**](MaterializedViewsV1beta2Api.md#v1beta2_materialized_views_name_recover_post) | **POST** /v1beta2/materialized_views/{name}/recover | recover a failed materialize view
[**v1beta2_materialized_views_name_resume_post**](MaterializedViewsV1beta2Api.md#v1beta2_materialized_views_name_resume_post) | **POST** /v1beta2/materialized_views/{name}/resume | resume a materialize view
[**v1beta2_materialized_views_name_stats_get**](MaterializedViewsV1beta2Api.md#v1beta2_materialized_views_name_stats_get) | **GET** /v1beta2/materialized_views/{name}/stats | get the stats of a materialize view
[**v1beta2_materialized_views_name_transfer_post**](MaterializedViewsV1beta2Api.md#v1beta2_materialized_views_name_transfer_post) | **POST** /v1beta2/materialized_views/{name}/transfer | transfer the leader of a shard of the materialize view


# **v1beta2_materialized_views_get**
> list[MaterializedView] v1beta2_materialized_views_get(expand=expand, db=db)

list materialize view

Get all materialize view.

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
api_instance = swagger_client.MaterializedViewsV1beta2Api(swagger_client.ApiClient(configuration))
expand = true # bool | whether the response should include optional metrics (`status_code`, `status`, `status_ts`, `lagging`, `memory`) or not (optional)
db = 'db_example' # str | database (optional)

try:
    # list materialize view
    api_response = api_instance.v1beta2_materialized_views_get(expand=expand, db=db)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling MaterializedViewsV1beta2Api->v1beta2_materialized_views_get: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **expand** | **bool**| whether the response should include optional metrics (&#x60;status_code&#x60;, &#x60;status&#x60;, &#x60;status_ts&#x60;, &#x60;lagging&#x60;, &#x60;memory&#x60;) or not | [optional] 
 **db** | **str**| database | [optional] 

### Return type

[**list[MaterializedView]**](MaterializedView.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_materialized_views_name_delete**
> v1beta2_materialized_views_name_delete(name, db=db)

delete a materialized view

Delete the materialized view with the given name.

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
api_instance = swagger_client.MaterializedViewsV1beta2Api(swagger_client.ApiClient(configuration))
name = 'name_example' # str | MaterializedView name
db = 'db_example' # str | database (optional)

try:
    # delete a materialized view
    api_instance.v1beta2_materialized_views_name_delete(name, db=db)
except ApiException as e:
    print("Exception when calling MaterializedViewsV1beta2Api->v1beta2_materialized_views_name_delete: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **name** | **str**| MaterializedView name | 
 **db** | **str**| database | [optional] 

### Return type

void (empty response body)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_materialized_views_name_get**
> MaterializedView v1beta2_materialized_views_name_get(name, db=db)

get a materialize view

Get a materialize view with the given name.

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
api_instance = swagger_client.MaterializedViewsV1beta2Api(swagger_client.ApiClient(configuration))
name = 'name_example' # str | MaterializedView name
db = 'db_example' # str | database (optional)

try:
    # get a materialize view
    api_response = api_instance.v1beta2_materialized_views_name_get(name, db=db)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling MaterializedViewsV1beta2Api->v1beta2_materialized_views_name_get: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **name** | **str**| MaterializedView name | 
 **db** | **str**| database | [optional] 

### Return type

[**MaterializedView**](MaterializedView.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_materialized_views_name_pause_post**
> v1beta2_materialized_views_name_pause_post(name, db=db, sync=sync)

pause a materialize view

Pause a materialize view.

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
api_instance = swagger_client.MaterializedViewsV1beta2Api(swagger_client.ApiClient(configuration))
name = 'name_example' # str | MaterializedView name
db = 'db_example' # str | database (optional)
sync = true # bool | whether wait until the materialized view is fully paused (optional)

try:
    # pause a materialize view
    api_instance.v1beta2_materialized_views_name_pause_post(name, db=db, sync=sync)
except ApiException as e:
    print("Exception when calling MaterializedViewsV1beta2Api->v1beta2_materialized_views_name_pause_post: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **name** | **str**| MaterializedView name | 
 **db** | **str**| database | [optional] 
 **sync** | **bool**| whether wait until the materialized view is fully paused | [optional] 

### Return type

void (empty response body)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_materialized_views_name_recover_post**
> v1beta2_materialized_views_name_recover_post(name, db=db)

recover a failed materialize view

Recover a failed materialize view.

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
api_instance = swagger_client.MaterializedViewsV1beta2Api(swagger_client.ApiClient(configuration))
name = 'name_example' # str | MaterializedView name
db = 'db_example' # str | database (optional)

try:
    # recover a failed materialize view
    api_instance.v1beta2_materialized_views_name_recover_post(name, db=db)
except ApiException as e:
    print("Exception when calling MaterializedViewsV1beta2Api->v1beta2_materialized_views_name_recover_post: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **name** | **str**| MaterializedView name | 
 **db** | **str**| database | [optional] 

### Return type

void (empty response body)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_materialized_views_name_resume_post**
> v1beta2_materialized_views_name_resume_post(name, db=db, sync=sync)

resume a materialize view

Resume a materialize view.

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
api_instance = swagger_client.MaterializedViewsV1beta2Api(swagger_client.ApiClient(configuration))
name = 'name_example' # str | MaterializedView name
db = 'db_example' # str | database (optional)
sync = true # bool | whether wait until the materialized view is fully resumed (optional)

try:
    # resume a materialize view
    api_instance.v1beta2_materialized_views_name_resume_post(name, db=db, sync=sync)
except ApiException as e:
    print("Exception when calling MaterializedViewsV1beta2Api->v1beta2_materialized_views_name_resume_post: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **name** | **str**| MaterializedView name | 
 **db** | **str**| database | [optional] 
 **sync** | **bool**| whether wait until the materialized view is fully resumed | [optional] 

### Return type

void (empty response body)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_materialized_views_name_stats_get**
> MaterializedViewStats v1beta2_materialized_views_name_stats_get(name, db=db)

get the stats of a materialize view

Get the stats of a materialize view with the given name.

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
api_instance = swagger_client.MaterializedViewsV1beta2Api(swagger_client.ApiClient(configuration))
name = 'name_example' # str | MaterializedView name
db = 'db_example' # str | database (optional)

try:
    # get the stats of a materialize view
    api_response = api_instance.v1beta2_materialized_views_name_stats_get(name, db=db)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling MaterializedViewsV1beta2Api->v1beta2_materialized_views_name_stats_get: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **name** | **str**| MaterializedView name | 
 **db** | **str**| database | [optional] 

### Return type

[**MaterializedViewStats**](MaterializedViewStats.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_materialized_views_name_transfer_post**
> v1beta2_materialized_views_name_transfer_post(name, transfer, db=db, sync=sync)

transfer the leader of a shard of the materialize view

Transfer the leader of a shard of the materialize view.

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
api_instance = swagger_client.MaterializedViewsV1beta2Api(swagger_client.ApiClient(configuration))
name = 'name_example' # str | MaterializedView name
transfer = swagger_client.TransferLeaderRequest() # TransferLeaderRequest | transfer leader request parameters
db = 'db_example' # str | database (optional)
sync = true # bool | whether wait until the leader is fully transffered (optional)

try:
    # transfer the leader of a shard of the materialize view
    api_instance.v1beta2_materialized_views_name_transfer_post(name, transfer, db=db, sync=sync)
except ApiException as e:
    print("Exception when calling MaterializedViewsV1beta2Api->v1beta2_materialized_views_name_transfer_post: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **name** | **str**| MaterializedView name | 
 **transfer** | [**TransferLeaderRequest**](TransferLeaderRequest.md)| transfer leader request parameters | 
 **db** | **str**| database | [optional] 
 **sync** | **bool**| whether wait until the leader is fully transffered | [optional] 

### Return type

void (empty response body)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

