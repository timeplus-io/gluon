# swagger_client.SourcesV1beta2Api

All URIs are relative to *http://localhost:8000/default/api*

Method | HTTP request | Description
------------- | ------------- | -------------
[**v1beta2_source_ddlinfer_post**](SourcesV1beta2Api.md#v1beta2_source_ddlinfer_post) | **POST** /v1beta2/source/ddlinfer | infer ddl from an existing event
[**v1beta2_source_infer_post**](SourcesV1beta2Api.md#v1beta2_source_infer_post) | **POST** /v1beta2/source/infer | infer schema from an existing event
[**v1beta2_source_kafka_topics_post**](SourcesV1beta2Api.md#v1beta2_source_kafka_topics_post) | **POST** /v1beta2/source/kafka/topics | list Kafka topics
[**v1beta2_source_match_post**](SourcesV1beta2Api.md#v1beta2_source_match_post) | **POST** /v1beta2/source/match | return streams that are compatible with provided events
[**v1beta2_source_preview_post**](SourcesV1beta2Api.md#v1beta2_source_preview_post) | **POST** /v1beta2/source/preview | preview a source
[**v1beta2_sources_get**](SourcesV1beta2Api.md#v1beta2_sources_get) | **GET** /v1beta2/sources | list sources
[**v1beta2_sources_id_delete**](SourcesV1beta2Api.md#v1beta2_sources_id_delete) | **DELETE** /v1beta2/sources/{id} | delete a source
[**v1beta2_sources_id_get**](SourcesV1beta2Api.md#v1beta2_sources_id_get) | **GET** /v1beta2/sources/{id} | get a source
[**v1beta2_sources_id_logs_get**](SourcesV1beta2Api.md#v1beta2_sources_id_logs_get) | **GET** /v1beta2/sources/{id}/logs | get the logs of a source
[**v1beta2_sources_id_patch**](SourcesV1beta2Api.md#v1beta2_sources_id_patch) | **PATCH** /v1beta2/sources/{id} | patch a source
[**v1beta2_sources_id_put**](SourcesV1beta2Api.md#v1beta2_sources_id_put) | **PUT** /v1beta2/sources/{id} | update a source
[**v1beta2_sources_id_start_post**](SourcesV1beta2Api.md#v1beta2_sources_id_start_post) | **POST** /v1beta2/sources/{id}/start | start a source
[**v1beta2_sources_id_stats_get**](SourcesV1beta2Api.md#v1beta2_sources_id_stats_get) | **GET** /v1beta2/sources/{id}/stats | get the stats of a source
[**v1beta2_sources_id_stop_post**](SourcesV1beta2Api.md#v1beta2_sources_id_stop_post) | **POST** /v1beta2/sources/{id}/stop | stop a source
[**v1beta2_sources_post**](SourcesV1beta2Api.md#v1beta2_sources_post) | **POST** /v1beta2/sources | create a source


# **v1beta2_source_ddlinfer_post**
> DDLInferResponse v1beta2_source_ddlinfer_post(request)

infer ddl from an existing event

This endpoint returns the inferred ddl for this particular event. The ddl can be used to create a new stream to store events like this.

### Example
```python
from __future__ import print_function
import time
import swagger_client
from swagger_client.rest import ApiException
from pprint import pprint

# create an instance of the API class
api_instance = swagger_client.SourcesV1beta2Api()
request = swagger_client.DDLInferRequest() # DDLInferRequest | event used to infer schema

try:
    # infer ddl from an existing event
    api_response = api_instance.v1beta2_source_ddlinfer_post(request)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling SourcesV1beta2Api->v1beta2_source_ddlinfer_post: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **request** | [**DDLInferRequest**](DDLInferRequest.md)| event used to infer schema | 

### Return type

[**DDLInferResponse**](DDLInferResponse.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_source_infer_post**
> EventInferResponse v1beta2_source_infer_post(request)

infer schema from an existing event

This endpoint returns the inferred schema for this particular event. The schema can be used to create a new stream to store events like this.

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
api_instance = swagger_client.SourcesV1beta2Api(swagger_client.ApiClient(configuration))
request = swagger_client.EventInferRequest() # EventInferRequest | event used to infer schema

try:
    # infer schema from an existing event
    api_response = api_instance.v1beta2_source_infer_post(request)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling SourcesV1beta2Api->v1beta2_source_infer_post: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **request** | [**EventInferRequest**](EventInferRequest.md)| event used to infer schema | 

### Return type

[**EventInferResponse**](EventInferResponse.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_source_kafka_topics_post**
> list[str] v1beta2_source_kafka_topics_post(request)

list Kafka topics

List kafka topics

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
api_instance = swagger_client.SourcesV1beta2Api(swagger_client.ApiClient(configuration))
request = swagger_client.V1beta2ListKafkaTopicRequest() # V1beta2ListKafkaTopicRequest | kakfa server properties

try:
    # list Kafka topics
    api_response = api_instance.v1beta2_source_kafka_topics_post(request)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling SourcesV1beta2Api->v1beta2_source_kafka_topics_post: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **request** | [**V1beta2ListKafkaTopicRequest**](V1beta2ListKafkaTopicRequest.md)| kakfa server properties | 

### Return type

**list[str]**

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_source_match_post**
> list[str] v1beta2_source_match_post(request, db=db)

return streams that are compatible with provided events

This endpoint can help you determine which stream(s) can be used to store those events.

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
api_instance = swagger_client.SourcesV1beta2Api(swagger_client.ApiClient(configuration))
request = swagger_client.StreamMatchRequest() # StreamMatchRequest | events to match
db = 'db_example' # str | database (optional)

try:
    # return streams that are compatible with provided events
    api_response = api_instance.v1beta2_source_match_post(request, db=db)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling SourcesV1beta2Api->v1beta2_source_match_post: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **request** | [**StreamMatchRequest**](StreamMatchRequest.md)| events to match | 
 **db** | **str**| database | [optional] 

### Return type

**list[str]**

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_source_preview_post**
> list[Event] v1beta2_source_preview_post(request)

preview a source

Get sample events from the source with the given ID. Please refer to create source for more details regarding `type` and `properties`.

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
api_instance = swagger_client.SourcesV1beta2Api(swagger_client.ApiClient(configuration))
request = swagger_client.SourcePreviewRequest() # SourcePreviewRequest | source properties for preview

try:
    # preview a source
    api_response = api_instance.v1beta2_source_preview_post(request)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling SourcesV1beta2Api->v1beta2_source_preview_post: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **request** | [**SourcePreviewRequest**](SourcePreviewRequest.md)| source properties for preview | 

### Return type

[**list[Event]**](Event.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_sources_get**
> list[Source] v1beta2_sources_get()

list sources

Get all sources.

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
api_instance = swagger_client.SourcesV1beta2Api(swagger_client.ApiClient(configuration))

try:
    # list sources
    api_response = api_instance.v1beta2_sources_get()
    pprint(api_response)
except ApiException as e:
    print("Exception when calling SourcesV1beta2Api->v1beta2_sources_get: %s\n" % e)
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**list[Source]**](Source.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_sources_id_delete**
> list[str] v1beta2_sources_id_delete(id)

delete a source

Delete the source with the given ID.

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
api_instance = swagger_client.SourcesV1beta2Api(swagger_client.ApiClient(configuration))
id = 'id_example' # str | source ID

try:
    # delete a source
    api_response = api_instance.v1beta2_sources_id_delete(id)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling SourcesV1beta2Api->v1beta2_sources_id_delete: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| source ID | 

### Return type

**list[str]**

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_sources_id_get**
> Source v1beta2_sources_id_get(id)

get a source

Get a source with the given ID.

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
api_instance = swagger_client.SourcesV1beta2Api(swagger_client.ApiClient(configuration))
id = 'id_example' # str | source ID

try:
    # get a source
    api_response = api_instance.v1beta2_sources_id_get(id)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling SourcesV1beta2Api->v1beta2_sources_id_get: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| source ID | 

### Return type

[**Source**](Source.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_sources_id_logs_get**
> list[str] v1beta2_sources_id_logs_get(id, lines)

get the logs of a source

Get the logs of a source with the given id.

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
api_instance = swagger_client.SourcesV1beta2Api(swagger_client.ApiClient(configuration))
id = 'id_example' # str | source ID
lines = 56 # int | number of lines

try:
    # get the logs of a source
    api_response = api_instance.v1beta2_sources_id_logs_get(id, lines)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling SourcesV1beta2Api->v1beta2_sources_id_logs_get: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| source ID | 
 **lines** | **int**| number of lines | 

### Return type

**list[str]**

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_sources_id_patch**
> Source v1beta2_sources_id_patch(id, source)

patch a source

patch the specific source with the given ID. Only stopped sources can be updated.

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
api_instance = swagger_client.SourcesV1beta2Api(swagger_client.ApiClient(configuration))
id = 'id_example' # str | source ID
source = swagger_client.PatchSourceRequest() # PatchSourceRequest | patch source request parameters

try:
    # patch a source
    api_response = api_instance.v1beta2_sources_id_patch(id, source)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling SourcesV1beta2Api->v1beta2_sources_id_patch: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| source ID | 
 **source** | [**PatchSourceRequest**](PatchSourceRequest.md)| patch source request parameters | 

### Return type

[**Source**](Source.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_sources_id_put**
> Source v1beta2_sources_id_put(id, source)

update a source

Update the specific source with the given ID. Only stopped sources can be updated.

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
api_instance = swagger_client.SourcesV1beta2Api(swagger_client.ApiClient(configuration))
id = 'id_example' # str | source ID
source = swagger_client.UpdateSourceRequest() # UpdateSourceRequest | update source request parameters

try:
    # update a source
    api_response = api_instance.v1beta2_sources_id_put(id, source)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling SourcesV1beta2Api->v1beta2_sources_id_put: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| source ID | 
 **source** | [**UpdateSourceRequest**](UpdateSourceRequest.md)| update source request parameters | 

### Return type

[**Source**](Source.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_sources_id_start_post**
> v1beta2_sources_id_start_post(id, sync=sync)

start a source

Start the source with the given ID.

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
api_instance = swagger_client.SourcesV1beta2Api(swagger_client.ApiClient(configuration))
id = 'id_example' # str | source ID
sync = true # bool | whether to wait until the source is started (default true) (optional)

try:
    # start a source
    api_instance.v1beta2_sources_id_start_post(id, sync=sync)
except ApiException as e:
    print("Exception when calling SourcesV1beta2Api->v1beta2_sources_id_start_post: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| source ID | 
 **sync** | **bool**| whether to wait until the source is started (default true) | [optional] 

### Return type

void (empty response body)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_sources_id_stats_get**
> Stats v1beta2_sources_id_stats_get(id, error_log_time_range, metrics_time_range)

get the stats of a source

Get the stats of a source with the given id.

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
api_instance = swagger_client.SourcesV1beta2Api(swagger_client.ApiClient(configuration))
id = 'id_example' # str | source ID
error_log_time_range = 'error_log_time_range_example' # str | 
metrics_time_range = 'metrics_time_range_example' # str | 

try:
    # get the stats of a source
    api_response = api_instance.v1beta2_sources_id_stats_get(id, error_log_time_range, metrics_time_range)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling SourcesV1beta2Api->v1beta2_sources_id_stats_get: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| source ID | 
 **error_log_time_range** | **str**|  | 
 **metrics_time_range** | **str**|  | 

### Return type

[**Stats**](Stats.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_sources_id_stop_post**
> v1beta2_sources_id_stop_post(id, sync=sync)

stop a source

Stop the source with the given ID.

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
api_instance = swagger_client.SourcesV1beta2Api(swagger_client.ApiClient(configuration))
id = 'id_example' # str | source ID
sync = true # bool | whether to wait until the source is stopped (default true) (optional)

try:
    # stop a source
    api_instance.v1beta2_sources_id_stop_post(id, sync=sync)
except ApiException as e:
    print("Exception when calling SourcesV1beta2Api->v1beta2_sources_id_stop_post: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| source ID | 
 **sync** | **bool**| whether to wait until the source is stopped (default true) | [optional] 

### Return type

void (empty response body)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_sources_post**
> Source v1beta2_sources_post(source)

create a source

Create a source. Please refer to the documentation of [source](https://docs.timeplus.com/source) for more details. # Supported Source Types:  **stream_generator** - template: specifies the template used to generate data, support iot,user_logins,devops - interval: optional, specifies the event interval. for example 200ms, default to 200ms  **websocket** - url: specifies the URL of the websocket server url - data_type: specifies the data type to use for creating the stream. support json,text, - open_message: optional, a message send to the server upon connection - open_message_type: optional, a flag to indicate the data type of open_message. support text,binary  **nats** - url: a list of URLs to connect to. for example [nats://127.0.0.1:4222] - subject: a subject to consume from. Supports wildcards for consuming multiple subjects. - data_type: specifies the data type to use for creating the stream. support json,text, - queue: optional, a queue group to consume as - nak_delay: optional, a delay duration on redelivering a message when negatively acknowledged. - prefetch_count: optional, the maximum number of messages to pull at a time. default to 524288 - tls.disable: optional, If set to true, disables TLS encryption, default to false - tls.skip_verify_server: optional, If set to true, skips server certificate verification when using TLS, default to false  **nats_jetstream** - url: a list of URLs to connect to. for example [nats://127.0.0.1:4222] - subject: a subject to consume from. Supports wildcards for consuming multiple subjects. - data_type: specifies the data type to use for creating the stream. support json,text, - queue: optional, a queue group to consume as - durable: optional, preserve the state of your consumer under a durable name - stream: optional, a stream to consume from. either a subject or stream must be specified - deliver: optional, determines which messages to deliver when consuming without a durable subscriber. support all,last. default to all - bind: optional, a bool indicates that the subscription should use an existing consumer. - ack_wait: optional, the maximum amount of time NATS server should wait for an ack from consumer. default to 30s - max_ack_pending: optional, the maximum number of outstanding acks to be allowed before consuming is halted. default to 1024 - tls.disable: optional, If set to true, disables TLS encryption, default to false - tls.skip_verify_server: optional, If set to true, skips server certificate verification when using TLS, default to false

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
api_instance = swagger_client.SourcesV1beta2Api(swagger_client.ApiClient(configuration))
source = swagger_client.CreateSourceRequest() # CreateSourceRequest | create source request parameters

try:
    # create a source
    api_response = api_instance.v1beta2_sources_post(source)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling SourcesV1beta2Api->v1beta2_sources_post: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **source** | [**CreateSourceRequest**](CreateSourceRequest.md)| create source request parameters | 

### Return type

[**Source**](Source.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

