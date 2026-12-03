# swagger_client.AppsV1beta2Api

All URIs are relative to *http://localhost:8000/default/api*

Method | HTTP request | Description
------------- | ------------- | -------------
[**v1beta2_apps_app_id_config_get**](AppsV1beta2Api.md#v1beta2_apps_app_id_config_get) | **GET** /v1beta2/apps/{app_id}/config | get app config
[**v1beta2_apps_app_id_config_put**](AppsV1beta2Api.md#v1beta2_apps_app_id_config_put) | **PUT** /v1beta2/apps/{app_id}/config | set app config
[**v1beta2_apps_app_id_delete**](AppsV1beta2Api.md#v1beta2_apps_app_id_delete) | **DELETE** /v1beta2/apps/{app_id} | uninstall an app
[**v1beta2_apps_app_id_events_get**](AppsV1beta2Api.md#v1beta2_apps_app_id_events_get) | **GET** /v1beta2/apps/{app_id}/events | list app events
[**v1beta2_apps_app_id_events_post**](AppsV1beta2Api.md#v1beta2_apps_app_id_events_post) | **POST** /v1beta2/apps/{app_id}/events | log an app event
[**v1beta2_apps_app_id_get**](AppsV1beta2Api.md#v1beta2_apps_app_id_get) | **GET** /v1beta2/apps/{app_id} | get an app
[**v1beta2_apps_app_id_put**](AppsV1beta2Api.md#v1beta2_apps_app_id_put) | **PUT** /v1beta2/apps/{app_id} | update an app
[**v1beta2_apps_app_id_upgrade_post**](AppsV1beta2Api.md#v1beta2_apps_app_id_upgrade_post) | **POST** /v1beta2/apps/{app_id}/upgrade | upgrade an app
[**v1beta2_apps_available_get**](AppsV1beta2Api.md#v1beta2_apps_available_get) | **GET** /v1beta2/apps/available | list available apps
[**v1beta2_apps_get**](AppsV1beta2Api.md#v1beta2_apps_get) | **GET** /v1beta2/apps | list apps
[**v1beta2_apps_install_post**](AppsV1beta2Api.md#v1beta2_apps_install_post) | **POST** /v1beta2/apps/install | install an app
[**v1beta2_apps_post**](AppsV1beta2Api.md#v1beta2_apps_post) | **POST** /v1beta2/apps | create an app


# **v1beta2_apps_app_id_config_get**
> list[AppConfigEntry] v1beta2_apps_app_id_config_get(app_id)

get app config

Get all config entries for an app.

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
api_instance = swagger_client.AppsV1beta2Api(swagger_client.ApiClient(configuration))
app_id = 'app_id_example' # str | app ID

try:
    # get app config
    api_response = api_instance.v1beta2_apps_app_id_config_get(app_id)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling AppsV1beta2Api->v1beta2_apps_app_id_config_get: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **app_id** | **str**| app ID | 

### Return type

[**list[AppConfigEntry]**](AppConfigEntry.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_apps_app_id_config_put**
> list[AppConfigEntry] v1beta2_apps_app_id_config_put(app_id, config)

set app config

Bulk upsert config entries for an app.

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
api_instance = swagger_client.AppsV1beta2Api(swagger_client.ApiClient(configuration))
app_id = 'app_id_example' # str | app ID
config = [swagger_client.AppConfigEntry()] # list[AppConfigEntry] | config entries

try:
    # set app config
    api_response = api_instance.v1beta2_apps_app_id_config_put(app_id, config)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling AppsV1beta2Api->v1beta2_apps_app_id_config_put: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **app_id** | **str**| app ID | 
 **config** | [**list[AppConfigEntry]**](AppConfigEntry.md)| config entries | 

### Return type

[**list[AppConfigEntry]**](AppConfigEntry.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_apps_app_id_delete**
> v1beta2_apps_app_id_delete(app_id, preserve_data=preserve_data)

uninstall an app

Uninstall an app, dropping all its Proton resources and dashboards.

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
api_instance = swagger_client.AppsV1beta2Api(swagger_client.ApiClient(configuration))
app_id = 'app_id_example' # str | App ID
preserve_data = true # bool | Keep streams and external tables (default false) (optional)

try:
    # uninstall an app
    api_instance.v1beta2_apps_app_id_delete(app_id, preserve_data=preserve_data)
except ApiException as e:
    print("Exception when calling AppsV1beta2Api->v1beta2_apps_app_id_delete: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **app_id** | **str**| App ID | 
 **preserve_data** | **bool**| Keep streams and external tables (default false) | [optional] 

### Return type

void (empty response body)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_apps_app_id_events_get**
> list[AppEvent] v1beta2_apps_app_id_events_get(app_id)

list app events

List lifecycle events for an app.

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
api_instance = swagger_client.AppsV1beta2Api(swagger_client.ApiClient(configuration))
app_id = 'app_id_example' # str | app ID

try:
    # list app events
    api_response = api_instance.v1beta2_apps_app_id_events_get(app_id)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling AppsV1beta2Api->v1beta2_apps_app_id_events_get: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **app_id** | **str**| app ID | 

### Return type

[**list[AppEvent]**](AppEvent.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_apps_app_id_events_post**
> AppEvent v1beta2_apps_app_id_events_post(app_id, event)

log an app event

Append a lifecycle event for an app.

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
api_instance = swagger_client.AppsV1beta2Api(swagger_client.ApiClient(configuration))
app_id = 'app_id_example' # str | app ID
event = swagger_client.AppEvent() # AppEvent | app event

try:
    # log an app event
    api_response = api_instance.v1beta2_apps_app_id_events_post(app_id, event)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling AppsV1beta2Api->v1beta2_apps_app_id_events_post: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **app_id** | **str**| app ID | 
 **event** | [**AppEvent**](AppEvent.md)| app event | 

### Return type

[**AppEvent**](AppEvent.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_apps_app_id_get**
> App v1beta2_apps_app_id_get(app_id)

get an app

Get a specific app record by ID.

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
api_instance = swagger_client.AppsV1beta2Api(swagger_client.ApiClient(configuration))
app_id = 'app_id_example' # str | app ID

try:
    # get an app
    api_response = api_instance.v1beta2_apps_app_id_get(app_id)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling AppsV1beta2Api->v1beta2_apps_app_id_get: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **app_id** | **str**| app ID | 

### Return type

[**App**](App.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_apps_app_id_put**
> App v1beta2_apps_app_id_put(app_id, app)

update an app

Update an app record.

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
api_instance = swagger_client.AppsV1beta2Api(swagger_client.ApiClient(configuration))
app_id = 'app_id_example' # str | app ID
app = swagger_client.AppInstance() # AppInstance | app instance

try:
    # update an app
    api_response = api_instance.v1beta2_apps_app_id_put(app_id, app)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling AppsV1beta2Api->v1beta2_apps_app_id_put: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **app_id** | **str**| app ID | 
 **app** | [**AppInstance**](AppInstance.md)| app instance | 

### Return type

[**App**](App.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_apps_app_id_upgrade_post**
> App v1beta2_apps_app_id_upgrade_post(app_id, file=file, url=url)

upgrade an app

Upgrade an installed app to a new version from a .tpapp file upload or URL.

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
api_instance = swagger_client.AppsV1beta2Api(swagger_client.ApiClient(configuration))
app_id = 'app_id_example' # str | App ID
file = '/path/to/file.txt' # file | New app package file (.tpapp) (optional)
url = 'url_example' # str | URL of the new .tpapp package (optional)

try:
    # upgrade an app
    api_response = api_instance.v1beta2_apps_app_id_upgrade_post(app_id, file=file, url=url)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling AppsV1beta2Api->v1beta2_apps_app_id_upgrade_post: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **app_id** | **str**| App ID | 
 **file** | **file**| New app package file (.tpapp) | [optional] 
 **url** | **str**| URL of the new .tpapp package | [optional] 

### Return type

[**App**](App.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: multipart/form-data, application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_apps_available_get**
> list[CatalogEntry] v1beta2_apps_available_get()

list available apps

List apps available in the remote registry catalog.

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
api_instance = swagger_client.AppsV1beta2Api(swagger_client.ApiClient(configuration))

try:
    # list available apps
    api_response = api_instance.v1beta2_apps_available_get()
    pprint(api_response)
except ApiException as e:
    print("Exception when calling AppsV1beta2Api->v1beta2_apps_available_get: %s\n" % e)
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**list[CatalogEntry]**](CatalogEntry.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_apps_get**
> list[App] v1beta2_apps_get()

list apps

List all installed app records.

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
api_instance = swagger_client.AppsV1beta2Api(swagger_client.ApiClient(configuration))

try:
    # list apps
    api_response = api_instance.v1beta2_apps_get()
    pprint(api_response)
except ApiException as e:
    print("Exception when calling AppsV1beta2Api->v1beta2_apps_get: %s\n" % e)
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**list[App]**](App.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_apps_install_post**
> App v1beta2_apps_install_post(file=file, db_name=db_name, url=url)

install an app

Install an app from a .tpapp file upload or a URL. Provisions Proton resources and dashboards.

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
api_instance = swagger_client.AppsV1beta2Api(swagger_client.ApiClient(configuration))
file = '/path/to/file.txt' # file | App package file (.tpapp) (optional)
db_name = 'db_name_example' # str | Database name override (optional)
url = 'url_example' # str | URL of the .tpapp package (optional)

try:
    # install an app
    api_response = api_instance.v1beta2_apps_install_post(file=file, db_name=db_name, url=url)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling AppsV1beta2Api->v1beta2_apps_install_post: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **file** | **file**| App package file (.tpapp) | [optional] 
 **db_name** | **str**| Database name override | [optional] 
 **url** | **str**| URL of the .tpapp package | [optional] 

### Return type

[**App**](App.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: multipart/form-data, application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_apps_post**
> App v1beta2_apps_post(app)

create an app

Register a new app record.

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
api_instance = swagger_client.AppsV1beta2Api(swagger_client.ApiClient(configuration))
app = swagger_client.AppInstance() # AppInstance | app instance

try:
    # create an app
    api_response = api_instance.v1beta2_apps_post(app)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling AppsV1beta2Api->v1beta2_apps_post: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **app** | [**AppInstance**](AppInstance.md)| app instance | 

### Return type

[**App**](App.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

