# swagger_client.UsersV1beta2Api

All URIs are relative to *http://localhost:8000/default/api*

Method | HTTP request | Description
------------- | ------------- | -------------
[**v1beta2_roles_get**](UsersV1beta2Api.md#v1beta2_roles_get) | **GET** /v1beta2/roles | list roles
[**v1beta2_users_get**](UsersV1beta2Api.md#v1beta2_users_get) | **GET** /v1beta2/users | list users
[**v1beta2_users_name_delete**](UsersV1beta2Api.md#v1beta2_users_name_delete) | **DELETE** /v1beta2/users/{name} | delete a user
[**v1beta2_users_name_get**](UsersV1beta2Api.md#v1beta2_users_name_get) | **GET** /v1beta2/users/{name} | get user
[**v1beta2_users_name_patch**](UsersV1beta2Api.md#v1beta2_users_name_patch) | **PATCH** /v1beta2/users/{name} | update user
[**v1beta2_users_post**](UsersV1beta2Api.md#v1beta2_users_post) | **POST** /v1beta2/users | create user


# **v1beta2_roles_get**
> list[UserRole] v1beta2_roles_get()

list roles

Get all roles.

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
api_instance = swagger_client.UsersV1beta2Api(swagger_client.ApiClient(configuration))

try:
    # list roles
    api_response = api_instance.v1beta2_roles_get()
    pprint(api_response)
except ApiException as e:
    print("Exception when calling UsersV1beta2Api->v1beta2_roles_get: %s\n" % e)
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**list[UserRole]**](UserRole.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_users_get**
> list[User] v1beta2_users_get()

list users

list users.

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
api_instance = swagger_client.UsersV1beta2Api(swagger_client.ApiClient(configuration))

try:
    # list users
    api_response = api_instance.v1beta2_users_get()
    pprint(api_response)
except ApiException as e:
    print("Exception when calling UsersV1beta2Api->v1beta2_users_get: %s\n" % e)
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**list[User]**](User.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_users_name_delete**
> v1beta2_users_name_delete(name)

delete a user

delete a user.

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
api_instance = swagger_client.UsersV1beta2Api(swagger_client.ApiClient(configuration))
name = 'name_example' # str | user name

try:
    # delete a user
    api_instance.v1beta2_users_name_delete(name)
except ApiException as e:
    print("Exception when calling UsersV1beta2Api->v1beta2_users_name_delete: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **name** | **str**| user name | 

### Return type

void (empty response body)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_users_name_get**
> User v1beta2_users_name_get(name)

get user

get a user.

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
api_instance = swagger_client.UsersV1beta2Api(swagger_client.ApiClient(configuration))
name = 'name_example' # str | user name

try:
    # get user
    api_response = api_instance.v1beta2_users_name_get(name)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling UsersV1beta2Api->v1beta2_users_name_get: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **name** | **str**| user name | 

### Return type

[**User**](User.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_users_name_patch**
> v1beta2_users_name_patch(name, user)

update user

update a user.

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
api_instance = swagger_client.UsersV1beta2Api(swagger_client.ApiClient(configuration))
name = 'name_example' # str | user name
user = swagger_client.UpdateUserRequest() # UpdateUserRequest | update user request parameters

try:
    # update user
    api_instance.v1beta2_users_name_patch(name, user)
except ApiException as e:
    print("Exception when calling UsersV1beta2Api->v1beta2_users_name_patch: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **name** | **str**| user name | 
 **user** | [**UpdateUserRequest**](UpdateUserRequest.md)| update user request parameters | 

### Return type

void (empty response body)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_users_post**
> v1beta2_users_post(user)

create user

create a user.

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
api_instance = swagger_client.UsersV1beta2Api(swagger_client.ApiClient(configuration))
user = swagger_client.CreateUserRequest() # CreateUserRequest | create user request parameters

try:
    # create user
    api_instance.v1beta2_users_post(user)
except ApiException as e:
    print("Exception when calling UsersV1beta2Api->v1beta2_users_post: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **user** | [**CreateUserRequest**](CreateUserRequest.md)| create user request parameters | 

### Return type

void (empty response body)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

