# swagger_client.PipelinesV1beta2Api

All URIs are relative to *http://localhost:8000/default/api*

Method | HTTP request | Description
------------- | ------------- | -------------
[**v1beta2_pipeline_parseddl_post**](PipelinesV1beta2Api.md#v1beta2_pipeline_parseddl_post) | **POST** /v1beta2/pipeline/parseddl | parse ddl
[**v1beta2_pipelines_get**](PipelinesV1beta2Api.md#v1beta2_pipelines_get) | **GET** /v1beta2/pipelines | list pipelines
[**v1beta2_pipelines_id_append_post**](PipelinesV1beta2Api.md#v1beta2_pipelines_id_append_post) | **POST** /v1beta2/pipelines/{id}/append | append nodes to a pipeline
[**v1beta2_pipelines_id_delete**](PipelinesV1beta2Api.md#v1beta2_pipelines_id_delete) | **DELETE** /v1beta2/pipelines/{id} | delete a pipeline
[**v1beta2_pipelines_id_get**](PipelinesV1beta2Api.md#v1beta2_pipelines_id_get) | **GET** /v1beta2/pipelines/{id} | get a pipeline
[**v1beta2_pipelines_post**](PipelinesV1beta2Api.md#v1beta2_pipelines_post) | **POST** /v1beta2/pipelines | create a pipeline


# **v1beta2_pipeline_parseddl_post**
> DDLParseResult v1beta2_pipeline_parseddl_post(ddl)

parse ddl

parse ddl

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
api_instance = swagger_client.PipelinesV1beta2Api(swagger_client.ApiClient(configuration))
ddl = 'ddl_example' # str | DDL to be parsed

try:
    # parse ddl
    api_response = api_instance.v1beta2_pipeline_parseddl_post(ddl)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling PipelinesV1beta2Api->v1beta2_pipeline_parseddl_post: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **ddl** | **str**| DDL to be parsed | 

### Return type

[**DDLParseResult**](DDLParseResult.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_pipelines_get**
> list[Pipeline] v1beta2_pipelines_get()

list pipelines

Get all pipelines.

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
api_instance = swagger_client.PipelinesV1beta2Api(swagger_client.ApiClient(configuration))

try:
    # list pipelines
    api_response = api_instance.v1beta2_pipelines_get()
    pprint(api_response)
except ApiException as e:
    print("Exception when calling PipelinesV1beta2Api->v1beta2_pipelines_get: %s\n" % e)
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**list[Pipeline]**](Pipeline.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_pipelines_id_append_post**
> v1beta2_pipelines_id_append_post(id, node)

append nodes to a pipeline

Append nodes to a pipeline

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
api_instance = swagger_client.PipelinesV1beta2Api(swagger_client.ApiClient(configuration))
id = 'id_example' # str | pipeline id
node = swagger_client.PipelineNode() # PipelineNode | nodes configuration

try:
    # append nodes to a pipeline
    api_instance.v1beta2_pipelines_id_append_post(id, node)
except ApiException as e:
    print("Exception when calling PipelinesV1beta2Api->v1beta2_pipelines_id_append_post: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| pipeline id | 
 **node** | [**PipelineNode**](PipelineNode.md)| nodes configuration | 

### Return type

void (empty response body)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_pipelines_id_delete**
> v1beta2_pipelines_id_delete(id)

delete a pipeline

Delete the pipeline with the given id.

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
api_instance = swagger_client.PipelinesV1beta2Api(swagger_client.ApiClient(configuration))
id = 'id_example' # str | pipeline id

try:
    # delete a pipeline
    api_instance.v1beta2_pipelines_id_delete(id)
except ApiException as e:
    print("Exception when calling PipelinesV1beta2Api->v1beta2_pipelines_id_delete: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| pipeline id | 

### Return type

void (empty response body)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_pipelines_id_get**
> Pipeline v1beta2_pipelines_id_get(id)

get a pipeline

Get a pipeline with the given name.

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
api_instance = swagger_client.PipelinesV1beta2Api(swagger_client.ApiClient(configuration))
id = 'id_example' # str | pipeline name

try:
    # get a pipeline
    api_response = api_instance.v1beta2_pipelines_id_get(id)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling PipelinesV1beta2Api->v1beta2_pipelines_id_get: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| pipeline name | 

### Return type

[**Pipeline**](Pipeline.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_pipelines_post**
> Pipeline v1beta2_pipelines_post(pipeline)

create a pipeline

Create a new pipeline with the given configuration.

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
api_instance = swagger_client.PipelinesV1beta2Api(swagger_client.ApiClient(configuration))
pipeline = swagger_client.CreatePipelineRequest() # CreatePipelineRequest | Pipeline configuration

try:
    # create a pipeline
    api_response = api_instance.v1beta2_pipelines_post(pipeline)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling PipelinesV1beta2Api->v1beta2_pipelines_post: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **pipeline** | [**CreatePipelineRequest**](CreatePipelineRequest.md)| Pipeline configuration | 

### Return type

[**Pipeline**](Pipeline.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

