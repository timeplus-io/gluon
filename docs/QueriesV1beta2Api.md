# swagger_client.QueriesV1beta2Api

All URIs are relative to *http://localhost:8000/default/api*

Method | HTTP request | Description
------------- | ------------- | -------------
[**v1beta2_exec_post**](QueriesV1beta2Api.md#v1beta2_exec_post) | **POST** /v1beta2/exec | execute a historical query or DDL
[**v1beta2_format_post**](QueriesV1beta2Api.md#v1beta2_format_post) | **POST** /v1beta2/format | format a query
[**v1beta2_queries_get**](QueriesV1beta2Api.md#v1beta2_queries_get) | **GET** /v1beta2/queries | list queries
[**v1beta2_queries_id_cancel_post**](QueriesV1beta2Api.md#v1beta2_queries_id_cancel_post) | **POST** /v1beta2/queries/{id}/cancel | cancel a query
[**v1beta2_queries_id_delete**](QueriesV1beta2Api.md#v1beta2_queries_id_delete) | **DELETE** /v1beta2/queries/{id} | delete a query
[**v1beta2_queries_id_get**](QueriesV1beta2Api.md#v1beta2_queries_id_get) | **GET** /v1beta2/queries/{id} | get a query
[**v1beta2_queries_id_pipeline_get**](QueriesV1beta2Api.md#v1beta2_queries_id_pipeline_get) | **GET** /v1beta2/queries/{id}/pipeline | get the pipeline for a query
[**v1beta2_queries_post**](QueriesV1beta2Api.md#v1beta2_queries_post) | **POST** /v1beta2/queries | execute a query and return the results
[**v1beta2_sqlanalyze_post**](QueriesV1beta2Api.md#v1beta2_sqlanalyze_post) | **POST** /v1beta2/sqlanalyze | analyze sql


# **v1beta2_exec_post**
> HistoricalQueryResponse v1beta2_exec_post(query)

execute a historical query or DDL

Execute a historical query or DDL. The client is responsible for specifying type of the query. If the SQL is not determinstic or it is a streaming query, please please consider using `queries` endpoint. * If failed to execute, please refer to the error code. * If `type` is `ddl` and it is executed successfully, it will return `204 No Content`. * If `type` is `historical` it is executed successfully, please refer to response `200`  **API keys:** accepted with the `sql` scope only.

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
api_instance = swagger_client.QueriesV1beta2Api(swagger_client.ApiClient(configuration))
query = swagger_client.ExecRequest() # ExecRequest | exec request parameters

try:
    # execute a historical query or DDL
    api_response = api_instance.v1beta2_exec_post(query)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling QueriesV1beta2Api->v1beta2_exec_post: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **query** | [**ExecRequest**](ExecRequest.md)| exec request parameters | 

### Return type

[**HistoricalQueryResponse**](HistoricalQueryResponse.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth), [BasicAuth](../README.md#BasicAuth), [BearerAuth](../README.md#BearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_format_post**
> FormatQueryResponse v1beta2_format_post(query)

format a query

Format the given query and make it easy to read.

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
api_instance = swagger_client.QueriesV1beta2Api(swagger_client.ApiClient(configuration))
query = swagger_client.FormatQueryRequest() # FormatQueryRequest | the query SQL to be formatted

try:
    # format a query
    api_response = api_instance.v1beta2_format_post(query)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling QueriesV1beta2Api->v1beta2_format_post: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **query** | [**FormatQueryRequest**](FormatQueryRequest.md)| the query SQL to be formatted | 

### Return type

[**FormatQueryResponse**](FormatQueryResponse.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_queries_get**
> list[Query] v1beta2_queries_get(tag=tag)

list queries

Get all queries.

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
api_instance = swagger_client.QueriesV1beta2Api(swagger_client.ApiClient(configuration))
tag = 'tag_example' # str | filter by tag (optional)

try:
    # list queries
    api_response = api_instance.v1beta2_queries_get(tag=tag)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling QueriesV1beta2Api->v1beta2_queries_get: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **tag** | **str**| filter by tag | [optional] 

### Return type

[**list[Query]**](Query.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_queries_id_cancel_post**
> v1beta2_queries_id_cancel_post(id)

cancel a query

Cancel the query with the given ID. If given query is not running, the request will do nothing. Otherwise, the query will be canceled and the `status` will be set to `canceled`  **API keys:** accepted with the `query` or `sql` scope.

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
api_instance = swagger_client.QueriesV1beta2Api(swagger_client.ApiClient(configuration))
id = 'id_example' # str | query ID

try:
    # cancel a query
    api_instance.v1beta2_queries_id_cancel_post(id)
except ApiException as e:
    print("Exception when calling QueriesV1beta2Api->v1beta2_queries_id_cancel_post: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| query ID | 

### Return type

void (empty response body)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth), [BasicAuth](../README.md#BasicAuth), [BearerAuth](../README.md#BearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_queries_id_delete**
> v1beta2_queries_id_delete(id)

delete a query

Delete the query with the given ID.  **API keys:** accepted with the `query` or `sql` scope.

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
api_instance = swagger_client.QueriesV1beta2Api(swagger_client.ApiClient(configuration))
id = 'id_example' # str | query ID

try:
    # delete a query
    api_instance.v1beta2_queries_id_delete(id)
except ApiException as e:
    print("Exception when calling QueriesV1beta2Api->v1beta2_queries_id_delete: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| query ID | 

### Return type

void (empty response body)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth), [BasicAuth](../README.md#BasicAuth), [BearerAuth](../README.md#BearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_queries_id_get**
> Query v1beta2_queries_id_get(id)

get a query

Get the query with the given ID.  **API keys:** accepted with the `query` or `sql` scope.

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
api_instance = swagger_client.QueriesV1beta2Api(swagger_client.ApiClient(configuration))
id = 'id_example' # str | query ID

try:
    # get a query
    api_response = api_instance.v1beta2_queries_id_get(id)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling QueriesV1beta2Api->v1beta2_queries_id_get: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| query ID | 

### Return type

[**Query**](Query.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth), [BasicAuth](../README.md#BasicAuth), [BearerAuth](../README.md#BearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_queries_id_pipeline_get**
> QueryPipeline v1beta2_queries_id_pipeline_get(id)

get the pipeline for a query

get the pipeline for a query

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
api_instance = swagger_client.QueriesV1beta2Api(swagger_client.ApiClient(configuration))
id = 'id_example' # str | query ID

try:
    # get the pipeline for a query
    api_response = api_instance.v1beta2_queries_id_pipeline_get(id)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling QueriesV1beta2Api->v1beta2_queries_id_pipeline_get: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| query ID | 

### Return type

[**QueryPipeline**](QueryPipeline.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_queries_post**
> Query v1beta2_queries_post(query)

execute a query and return the results

Execute a query and return the results. The client can submit any query type and the server will dynamically detect the query type and handle it differently. This endpoint should be used if the SQL is not deterministic. For example, the end users can type any SQL they want. If the SQL is deterministic, please consider using `exec` endpoint. * If this is a DDL query and it is executed successfully, it will return `204 No Content`. * If this is a DDL query and it fails to be executed (e.g. wrong schema), the response content type will be `application/json`. Please refer to the failure codes in Responses section below. * If this is a select-like query and it is executed successfully, the response content type will be `text/event-stream` and the result will be streamed back to the client via this SSE channel. * If this is a select-like query and it fails to be executed (e.g. wrong schema), the response content type will be `application/json`. Please refer to the failure codes in Responses section below.  **For SSE** There are 3 types of data that will be sent to SSE channel 1. Query (type `query`): The first event of the result will ALWAYS be this type. 2. Metrics (type `metrics`): The query metrics in JSON. They will be sent every 1 seconds. 3. Data (the type is empty): The query result. **Notice on data encoding** Due to the limited data type supported by JSON (https://datatracker.ietf.org/doc/html/rfc4627#section-2.1), we use the following rules to encode result. 1. For infinity, -infinity and NaN, we will enable them as string with value `\"inf\"`, `\"-inf\"`, `\"nan\"` 2. For any big int type such as (u)int128, (u)int256, we will encode it as string.  **API keys:** accepted with the `sql` scope for any statement, or with the `query` scope when the request is a single read statement (SELECT, WITH, SHOW, DESCRIBE, EXPLAIN); anything else answers 403.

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
api_instance = swagger_client.QueriesV1beta2Api(swagger_client.ApiClient(configuration))
query = swagger_client.CreateQueryRequestV1Beta2() # CreateQueryRequestV1Beta2 | query request parameters

try:
    # execute a query and return the results
    api_response = api_instance.v1beta2_queries_post(query)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling QueriesV1beta2Api->v1beta2_queries_post: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **query** | [**CreateQueryRequestV1Beta2**](CreateQueryRequestV1Beta2.md)| query request parameters | 

### Return type

[**Query**](Query.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth), [BasicAuth](../README.md#BasicAuth), [BearerAuth](../README.md#BearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, text/event-stream

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_sqlanalyze_post**
> SQLAnalyzeResult v1beta2_sqlanalyze_post(query)

analyze sql

analyze sql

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
api_instance = swagger_client.QueriesV1beta2Api(swagger_client.ApiClient(configuration))
query = swagger_client.AnalyzeSQLRequest() # AnalyzeSQLRequest | sql request parameters

try:
    # analyze sql
    api_response = api_instance.v1beta2_sqlanalyze_post(query)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling QueriesV1beta2Api->v1beta2_sqlanalyze_post: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **query** | [**AnalyzeSQLRequest**](AnalyzeSQLRequest.md)| sql request parameters | 

### Return type

[**SQLAnalyzeResult**](SQLAnalyzeResult.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

