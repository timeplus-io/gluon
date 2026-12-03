# swagger_client.StreamsV1beta2Api

All URIs are relative to *http://localhost:8000/default/api*

Method | HTTP request | Description
------------- | ------------- | -------------
[**v1beta2_streams_get**](StreamsV1beta2Api.md#v1beta2_streams_get) | **GET** /v1beta2/streams | list streams
[**v1beta2_streams_name_delete**](StreamsV1beta2Api.md#v1beta2_streams_name_delete) | **DELETE** /v1beta2/streams/{name} | delete a stream
[**v1beta2_streams_name_get**](StreamsV1beta2Api.md#v1beta2_streams_name_get) | **GET** /v1beta2/streams/{name} | get a stream
[**v1beta2_streams_name_ingest_post**](StreamsV1beta2Api.md#v1beta2_streams_name_ingest_post) | **POST** /v1beta2/streams/{name}/ingest | ingest data
[**v1beta2_streams_name_stats_get**](StreamsV1beta2Api.md#v1beta2_streams_name_stats_get) | **GET** /v1beta2/streams/{name}/stats | get the stats of a stream


# **v1beta2_streams_get**
> list[Stream] v1beta2_streams_get(expand=expand, db=db)

list streams

Get all streams.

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
api_instance = swagger_client.StreamsV1beta2Api(swagger_client.ApiClient(configuration))
expand = true # bool | whether the response should include optional metrics (`row_count`, `streaming_data_bytes`, `historical_data_bytes`) or not. Some types of the stream doesn't have metrics. For example: `MySQL`, `PostgreSQL` and `Iceberg` (optional)
db = 'db_example' # str | database (optional)

try:
    # list streams
    api_response = api_instance.v1beta2_streams_get(expand=expand, db=db)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling StreamsV1beta2Api->v1beta2_streams_get: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **expand** | **bool**| whether the response should include optional metrics (&#x60;row_count&#x60;, &#x60;streaming_data_bytes&#x60;, &#x60;historical_data_bytes&#x60;) or not. Some types of the stream doesn&#39;t have metrics. For example: &#x60;MySQL&#x60;, &#x60;PostgreSQL&#x60; and &#x60;Iceberg&#x60; | [optional] 
 **db** | **str**| database | [optional] 

### Return type

[**list[Stream]**](Stream.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_streams_name_delete**
> v1beta2_streams_name_delete(name, db=db)

delete a stream

Delete the stream with the given name.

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
api_instance = swagger_client.StreamsV1beta2Api(swagger_client.ApiClient(configuration))
name = 'name_example' # str | stream name
db = 'db_example' # str | database (optional)

try:
    # delete a stream
    api_instance.v1beta2_streams_name_delete(name, db=db)
except ApiException as e:
    print("Exception when calling StreamsV1beta2Api->v1beta2_streams_name_delete: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **name** | **str**| stream name | 
 **db** | **str**| database | [optional] 

### Return type

void (empty response body)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_streams_name_get**
> Stream v1beta2_streams_name_get(name, db=db)

get a stream

Get a stream with the given name.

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
api_instance = swagger_client.StreamsV1beta2Api(swagger_client.ApiClient(configuration))
name = 'name_example' # str | stream name
db = 'db_example' # str | database (optional)

try:
    # get a stream
    api_response = api_instance.v1beta2_streams_name_get(name, db=db)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling StreamsV1beta2Api->v1beta2_streams_name_get: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **name** | **str**| stream name | 
 **db** | **str**| database | [optional] 

### Return type

[**Stream**](Stream.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_streams_name_ingest_post**
> v1beta2_streams_name_ingest_post(name, query, db=db, format=format)

ingest data

Ingest data to a stream with the given name. For formats are supported: * compact JSON: when `Content-Type` is set to one of `application/json`, `application/json;format=compact`, `application/vnd.timeplus+json`, `application/vnd.timeplus+json;format=compat`, or set `format` query parameter with value `compact`. And this is the API's default format. * JSON stream: when `Content-Type` is set to one of `application/json;format=streaming`, `application/vnd.timeplus+json;format=streaming`, or set `format` query parameter with value `streaming`. * raw string: when `Content-Type` is set to one of `text/plain`, `text/plain;format=raw`, or set `format` query parameter with value `raw`. * string lines: when `Content-Type` is set to `text/plain;format=lines`, or set `format` query parameter with value `lines`. * refer to https://docs.timeplus.com/docs/ingest-api for more information *   **API keys:** accepted with the `ingest` scope; a key limited to a list of streams may only ingest into those.

### Example
```python
from __future__ import print_function
import time
import swagger_client
from swagger_client.rest import ApiException
from pprint import pprint

# Configure API key authorization: ApiKeyAuth
configuration = swagger_client.Configuration()
configuration.api_key['X-Api-Key'] = 'YOUR_API_KEY'
# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['X-Api-Key'] = 'Bearer'
# Configure HTTP basic authorization: BasicAuth
configuration = swagger_client.Configuration()
configuration.username = 'YOUR_USERNAME'
configuration.password = 'YOUR_PASSWORD'
# Configure API key authorization: BearerAuth
configuration = swagger_client.Configuration()
configuration.api_key['Authorization'] = 'YOUR_API_KEY'
# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['Authorization'] = 'Bearer'

# create an instance of the API class
api_instance = swagger_client.StreamsV1beta2Api(swagger_client.ApiClient(configuration))
name = 'name_example' # str | stream name
query = swagger_client.IngestData() # IngestData | ingest data
db = 'db_example' # str | database (optional)
format = 'format_example' # str | enfoce payload format, if it is set, it overwrite the Content-Type header (optional)

try:
    # ingest data
    api_instance.v1beta2_streams_name_ingest_post(name, query, db=db, format=format)
except ApiException as e:
    print("Exception when calling StreamsV1beta2Api->v1beta2_streams_name_ingest_post: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **name** | **str**| stream name | 
 **query** | [**IngestData**](IngestData.md)| ingest data | 
 **db** | **str**| database | [optional] 
 **format** | **str**| enfoce payload format, if it is set, it overwrite the Content-Type header | [optional] 

### Return type

void (empty response body)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth), [BasicAuth](../README.md#BasicAuth), [BearerAuth](../README.md#BearerAuth)

### HTTP request headers

 - **Content-Type**: application/json, application/vnd.timeplus+json, application/json;format=compat, application/vnd.timeplus+json;format=compat, application/json;format=stream, application/vnd.timeplus+json;format=stream, application/x-ndjson, text/plain, text/plain;format=raw, text/plain;format=lines
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_streams_name_stats_get**
> StreamStats v1beta2_streams_name_stats_get(name, db=db)

get the stats of a stream

Get the stats of a stream with the given name.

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
api_instance = swagger_client.StreamsV1beta2Api(swagger_client.ApiClient(configuration))
name = 'name_example' # str | stream name
db = 'db_example' # str | database (optional)

try:
    # get the stats of a stream
    api_response = api_instance.v1beta2_streams_name_stats_get(name, db=db)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling StreamsV1beta2Api->v1beta2_streams_name_stats_get: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **name** | **str**| stream name | 
 **db** | **str**| database | [optional] 

### Return type

[**StreamStats**](StreamStats.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

