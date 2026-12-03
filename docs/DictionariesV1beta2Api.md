# swagger_client.DictionariesV1beta2Api

All URIs are relative to *http://localhost:8000/default/api*

Method | HTTP request | Description
------------- | ------------- | -------------
[**v1beta2_dictionaries_get**](DictionariesV1beta2Api.md#v1beta2_dictionaries_get) | **GET** /v1beta2/dictionaries | list dictionary
[**v1beta2_dictionaries_name_delete**](DictionariesV1beta2Api.md#v1beta2_dictionaries_name_delete) | **DELETE** /v1beta2/dictionaries/{name} | delete a dictionary
[**v1beta2_dictionaries_name_get**](DictionariesV1beta2Api.md#v1beta2_dictionaries_name_get) | **GET** /v1beta2/dictionaries/{name} | get a dictionary


# **v1beta2_dictionaries_get**
> list[Dictionary] v1beta2_dictionaries_get(db=db)

list dictionary

Get all dictionaries.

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
api_instance = swagger_client.DictionariesV1beta2Api(swagger_client.ApiClient(configuration))
db = 'db_example' # str | database (optional)

try:
    # list dictionary
    api_response = api_instance.v1beta2_dictionaries_get(db=db)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling DictionariesV1beta2Api->v1beta2_dictionaries_get: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **db** | **str**| database | [optional] 

### Return type

[**list[Dictionary]**](Dictionary.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_dictionaries_name_delete**
> v1beta2_dictionaries_name_delete(name, db=db)

delete a dictionary

Delete the dictionary with the given name.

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
api_instance = swagger_client.DictionariesV1beta2Api(swagger_client.ApiClient(configuration))
name = 'name_example' # str | dictionary name
db = 'db_example' # str | database (optional)

try:
    # delete a dictionary
    api_instance.v1beta2_dictionaries_name_delete(name, db=db)
except ApiException as e:
    print("Exception when calling DictionariesV1beta2Api->v1beta2_dictionaries_name_delete: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **name** | **str**| dictionary name | 
 **db** | **str**| database | [optional] 

### Return type

void (empty response body)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_dictionaries_name_get**
> Dictionary v1beta2_dictionaries_name_get(name, db=db)

get a dictionary

Get the dictionary with the given name.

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
api_instance = swagger_client.DictionariesV1beta2Api(swagger_client.ApiClient(configuration))
name = 'name_example' # str | dictionary name
db = 'db_example' # str | database (optional)

try:
    # get a dictionary
    api_response = api_instance.v1beta2_dictionaries_name_get(name, db=db)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling DictionariesV1beta2Api->v1beta2_dictionaries_name_get: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **name** | **str**| dictionary name | 
 **db** | **str**| database | [optional] 

### Return type

[**Dictionary**](Dictionary.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

