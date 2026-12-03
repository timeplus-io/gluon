# swagger_client.ExternalStreamsV1beta2Api

All URIs are relative to *http://localhost:8000/default/api*

Method | HTTP request | Description
------------- | ------------- | -------------
[**v1beta2_external_streams_get**](ExternalStreamsV1beta2Api.md#v1beta2_external_streams_get) | **GET** /v1beta2/external_streams | list external streams
[**v1beta2_external_streams_name_delete**](ExternalStreamsV1beta2Api.md#v1beta2_external_streams_name_delete) | **DELETE** /v1beta2/external_streams/{name} | delete an external stream
[**v1beta2_external_streams_name_get**](ExternalStreamsV1beta2Api.md#v1beta2_external_streams_name_get) | **GET** /v1beta2/external_streams/{name} | get an external stream
[**v1beta2_external_streams_preview_post**](ExternalStreamsV1beta2Api.md#v1beta2_external_streams_preview_post) | **POST** /v1beta2/external_streams/preview | preview an external stream


# **v1beta2_external_streams_get**
> list[ExternalStream] v1beta2_external_streams_get(db=db)

list external streams

Get all external streams.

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
api_instance = swagger_client.ExternalStreamsV1beta2Api(swagger_client.ApiClient(configuration))
db = 'db_example' # str | database (optional)

try:
    # list external streams
    api_response = api_instance.v1beta2_external_streams_get(db=db)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling ExternalStreamsV1beta2Api->v1beta2_external_streams_get: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **db** | **str**| database | [optional] 

### Return type

[**list[ExternalStream]**](ExternalStream.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_external_streams_name_delete**
> v1beta2_external_streams_name_delete(name, db=db)

delete an external stream

Delete the external stream with the given name.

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
api_instance = swagger_client.ExternalStreamsV1beta2Api(swagger_client.ApiClient(configuration))
name = 'name_example' # str | external stream name
db = 'db_example' # str | database (optional)

try:
    # delete an external stream
    api_instance.v1beta2_external_streams_name_delete(name, db=db)
except ApiException as e:
    print("Exception when calling ExternalStreamsV1beta2Api->v1beta2_external_streams_name_delete: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **name** | **str**| external stream name | 
 **db** | **str**| database | [optional] 

### Return type

void (empty response body)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_external_streams_name_get**
> ExternalStream v1beta2_external_streams_name_get(name, db=db)

get an external stream

Get the external stream with the given name.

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
api_instance = swagger_client.ExternalStreamsV1beta2Api(swagger_client.ApiClient(configuration))
name = 'name_example' # str | external stream name
db = 'db_example' # str | database (optional)

try:
    # get an external stream
    api_response = api_instance.v1beta2_external_streams_name_get(name, db=db)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling ExternalStreamsV1beta2Api->v1beta2_external_streams_name_get: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **name** | **str**| external stream name | 
 **db** | **str**| database | [optional] 

### Return type

[**ExternalStream**](ExternalStream.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_external_streams_preview_post**
> list[Event] v1beta2_external_streams_preview_post(stream, db=db)

preview an external stream

Preview an external stream. If the data format is `JSONEachRow`, the response event will be a JSON object. If it is other type such as Protobuf, the response event will only contain one `raw` field, which is the raw bytes of the event.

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
api_instance = swagger_client.ExternalStreamsV1beta2Api(swagger_client.ApiClient(configuration))
stream = swagger_client.PreviewExternalStreamRequest() # PreviewExternalStreamRequest | preview external stream request parameters
db = 'db_example' # str | database (optional)

try:
    # preview an external stream
    api_response = api_instance.v1beta2_external_streams_preview_post(stream, db=db)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling ExternalStreamsV1beta2Api->v1beta2_external_streams_preview_post: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **stream** | [**PreviewExternalStreamRequest**](PreviewExternalStreamRequest.md)| preview external stream request parameters | 
 **db** | **str**| database | [optional] 

### Return type

[**list[Event]**](Event.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

