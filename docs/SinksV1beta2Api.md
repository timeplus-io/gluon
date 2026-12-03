# swagger_client.SinksV1beta2Api

All URIs are relative to *http://localhost:8000/default/api*

Method | HTTP request | Description
------------- | ------------- | -------------
[**v1beta2_sinks_get**](SinksV1beta2Api.md#v1beta2_sinks_get) | **GET** /v1beta2/sinks | list sinks
[**v1beta2_sinks_id_delete**](SinksV1beta2Api.md#v1beta2_sinks_id_delete) | **DELETE** /v1beta2/sinks/{id} | delete a sink
[**v1beta2_sinks_id_get**](SinksV1beta2Api.md#v1beta2_sinks_id_get) | **GET** /v1beta2/sinks/{id} | get a sink
[**v1beta2_sinks_id_logs_get**](SinksV1beta2Api.md#v1beta2_sinks_id_logs_get) | **GET** /v1beta2/sinks/{id}/logs | get the logs of a sink
[**v1beta2_sinks_id_patch**](SinksV1beta2Api.md#v1beta2_sinks_id_patch) | **PATCH** /v1beta2/sinks/{id} | patch a sink
[**v1beta2_sinks_id_put**](SinksV1beta2Api.md#v1beta2_sinks_id_put) | **PUT** /v1beta2/sinks/{id} | [DEPRECATED] update a sink
[**v1beta2_sinks_id_start_post**](SinksV1beta2Api.md#v1beta2_sinks_id_start_post) | **POST** /v1beta2/sinks/{id}/start | start a sink
[**v1beta2_sinks_id_stats_get**](SinksV1beta2Api.md#v1beta2_sinks_id_stats_get) | **GET** /v1beta2/sinks/{id}/stats | get the stats of a sink
[**v1beta2_sinks_id_stop_post**](SinksV1beta2Api.md#v1beta2_sinks_id_stop_post) | **POST** /v1beta2/sinks/{id}/stop | stop a sink
[**v1beta2_sinks_post**](SinksV1beta2Api.md#v1beta2_sinks_post) | **POST** /v1beta2/sinks | create a sink


# **v1beta2_sinks_get**
> list[Sink] v1beta2_sinks_get()

list sinks

Get all sinks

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
api_instance = swagger_client.SinksV1beta2Api(swagger_client.ApiClient(configuration))

try:
    # list sinks
    api_response = api_instance.v1beta2_sinks_get()
    pprint(api_response)
except ApiException as e:
    print("Exception when calling SinksV1beta2Api->v1beta2_sinks_get: %s\n" % e)
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**list[Sink]**](Sink.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_sinks_id_delete**
> list[str] v1beta2_sinks_id_delete(id)

delete a sink

Delete a sink with the given ID.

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
api_instance = swagger_client.SinksV1beta2Api(swagger_client.ApiClient(configuration))
id = 'id_example' # str | sink ID

try:
    # delete a sink
    api_response = api_instance.v1beta2_sinks_id_delete(id)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling SinksV1beta2Api->v1beta2_sinks_id_delete: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| sink ID | 

### Return type

**list[str]**

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_sinks_id_get**
> Sink v1beta2_sinks_id_get(id)

get a sink

Get a sink with the given ID.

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
api_instance = swagger_client.SinksV1beta2Api(swagger_client.ApiClient(configuration))
id = 'id_example' # str | sink ID

try:
    # get a sink
    api_response = api_instance.v1beta2_sinks_id_get(id)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling SinksV1beta2Api->v1beta2_sinks_id_get: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| sink ID | 

### Return type

[**Sink**](Sink.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_sinks_id_logs_get**
> list[str] v1beta2_sinks_id_logs_get(id, lines)

get the logs of a sink

Get the logs of a sink with the given id.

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
api_instance = swagger_client.SinksV1beta2Api(swagger_client.ApiClient(configuration))
id = 'id_example' # str | sink ID
lines = 56 # int | number of lines

try:
    # get the logs of a sink
    api_response = api_instance.v1beta2_sinks_id_logs_get(id, lines)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling SinksV1beta2Api->v1beta2_sinks_id_logs_get: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| sink ID | 
 **lines** | **int**| number of lines | 

### Return type

**list[str]**

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_sinks_id_patch**
> Sink v1beta2_sinks_id_patch(id, sink)

patch a sink

patch the specific sink with the given ID. The pipeline will be restarted and the checkpoint will be kept.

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
api_instance = swagger_client.SinksV1beta2Api(swagger_client.ApiClient(configuration))
id = 'id_example' # str | sink ID
sink = swagger_client.PatchSinkRequest() # PatchSinkRequest | patch sink request parameters

try:
    # patch a sink
    api_response = api_instance.v1beta2_sinks_id_patch(id, sink)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling SinksV1beta2Api->v1beta2_sinks_id_patch: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| sink ID | 
 **sink** | [**PatchSinkRequest**](PatchSinkRequest.md)| patch sink request parameters | 

### Return type

[**Sink**](Sink.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_sinks_id_put**
> Sink v1beta2_sinks_id_put(id, sink)

[DEPRECATED] update a sink

Update the specific sink with the given ID.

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
api_instance = swagger_client.SinksV1beta2Api(swagger_client.ApiClient(configuration))
id = 'id_example' # str | sink ID
sink = swagger_client.CreateSinkRequest() # CreateSinkRequest | update sink request parameters

try:
    # [DEPRECATED] update a sink
    api_response = api_instance.v1beta2_sinks_id_put(id, sink)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling SinksV1beta2Api->v1beta2_sinks_id_put: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| sink ID | 
 **sink** | [**CreateSinkRequest**](CreateSinkRequest.md)| update sink request parameters | 

### Return type

[**Sink**](Sink.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_sinks_id_start_post**
> v1beta2_sinks_id_start_post(id)

start a sink

Start the sink with the given ID.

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
api_instance = swagger_client.SinksV1beta2Api(swagger_client.ApiClient(configuration))
id = 'id_example' # str | sink ID

try:
    # start a sink
    api_instance.v1beta2_sinks_id_start_post(id)
except ApiException as e:
    print("Exception when calling SinksV1beta2Api->v1beta2_sinks_id_start_post: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| sink ID | 

### Return type

void (empty response body)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_sinks_id_stats_get**
> SinkStats v1beta2_sinks_id_stats_get(id, error_log_time_range, metrics_time_range)

get the stats of a sink

Get the stats of a sink with the given id.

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
api_instance = swagger_client.SinksV1beta2Api(swagger_client.ApiClient(configuration))
id = 'id_example' # str | sink ID
error_log_time_range = 'error_log_time_range_example' # str | 
metrics_time_range = 'metrics_time_range_example' # str | 

try:
    # get the stats of a sink
    api_response = api_instance.v1beta2_sinks_id_stats_get(id, error_log_time_range, metrics_time_range)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling SinksV1beta2Api->v1beta2_sinks_id_stats_get: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| sink ID | 
 **error_log_time_range** | **str**|  | 
 **metrics_time_range** | **str**|  | 

### Return type

[**SinkStats**](SinkStats.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_sinks_id_stop_post**
> v1beta2_sinks_id_stop_post(id)

stop a sink

Stop the sink with the given ID from sending out data. The underlying materialized view will be paused.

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
api_instance = swagger_client.SinksV1beta2Api(swagger_client.ApiClient(configuration))
id = 'id_example' # str | sink ID

try:
    # stop a sink
    api_instance.v1beta2_sinks_id_stop_post(id)
except ApiException as e:
    print("Exception when calling SinksV1beta2Api->v1beta2_sinks_id_stop_post: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| sink ID | 

### Return type

void (empty response body)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_sinks_post**
> Sink v1beta2_sinks_post(sink)

create a sink

Create a sink. Please refer to the documentation of [sink](https://docs.timeplus.com/destination) for more details. # Supported Sink Types:  **http** - url: specifies the URL of http - content_type: optional, specifies the content type - http_method: optional, specifies the http method, default to POST - payload_field: optional, the payload of the http request, you can use template (https://pkg.go.dev/text/template) to substitute the field of query result you want to reference - http_header: optional, http header object, default to {} - paralism: optional, specifies the paralism number schema, default to 1 - retries: optional, specifies the retries number, default to 0 - retry_interval: optional, specifies the interval between retries, default to 10s - timeout: optional, http timeout interval, default to 10s - oauth2: specifies oauth2 configuration - oauth2.enabled: optional, whether to enable oauth2, default to false - oauth2.client_key: optional, client key - oauth2.client_secret: optinoal, client secret - oauth2.token_url: optional, token url - oauth2.scopes: optional, list of scope strings  **slack** - url: the webhook URL of the slack channel, which is considered as a secret - template: optional, the template used to send query result to slack, use template to replace the field of query result you want to reference. in case it is empty, will encode the event into JSON format - header: optional, the http header, default to {}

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
api_instance = swagger_client.SinksV1beta2Api(swagger_client.ApiClient(configuration))
sink = swagger_client.CreateSinkRequest() # CreateSinkRequest | create sink request parameters

try:
    # create a sink
    api_response = api_instance.v1beta2_sinks_post(sink)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling SinksV1beta2Api->v1beta2_sinks_post: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **sink** | [**CreateSinkRequest**](CreateSinkRequest.md)| create sink request parameters | 

### Return type

[**Sink**](Sink.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

