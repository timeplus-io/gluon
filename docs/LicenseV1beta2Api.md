# swagger_client.LicenseV1beta2Api

All URIs are relative to *http://localhost:8000/default/api*

Method | HTTP request | Description
------------- | ------------- | -------------
[**v1beta2_licenses_get**](LicenseV1beta2Api.md#v1beta2_licenses_get) | **GET** /v1beta2/licenses | list all licenses
[**v1beta2_licenses_post**](LicenseV1beta2Api.md#v1beta2_licenses_post) | **POST** /v1beta2/licenses | upload and create a license
[**v1beta2_licenses_trial_post**](LicenseV1beta2Api.md#v1beta2_licenses_trial_post) | **POST** /v1beta2/licenses/trial | create a trial license and start to use Timeplus
[**v1beta2_licenses_usage_get**](LicenseV1beta2Api.md#v1beta2_licenses_usage_get) | **GET** /v1beta2/licenses/usage | get the usage history
[**v1beta2_licenses_validations_get**](LicenseV1beta2Api.md#v1beta2_licenses_validations_get) | **GET** /v1beta2/licenses/validations | get license validation result


# **v1beta2_licenses_get**
> list[License] v1beta2_licenses_get()

list all licenses

list all licenses

### Example
```python
from __future__ import print_function
import time
import swagger_client
from swagger_client.rest import ApiException
from pprint import pprint

# create an instance of the API class
api_instance = swagger_client.LicenseV1beta2Api()

try:
    # list all licenses
    api_response = api_instance.v1beta2_licenses_get()
    pprint(api_response)
except ApiException as e:
    print("Exception when calling LicenseV1beta2Api->v1beta2_licenses_get: %s\n" % e)
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**list[License]**](License.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_licenses_post**
> v1beta2_licenses_post(key, file)

upload and create a license

upload and create a license.

### Example
```python
from __future__ import print_function
import time
import swagger_client
from swagger_client.rest import ApiException
from pprint import pprint

# create an instance of the API class
api_instance = swagger_client.LicenseV1beta2Api()
key = 'key_example' # str | encryption key for license file
file = '/path/to/file.txt' # file | license file

try:
    # upload and create a license
    api_instance.v1beta2_licenses_post(key, file)
except ApiException as e:
    print("Exception when calling LicenseV1beta2Api->v1beta2_licenses_post: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **key** | **str**| encryption key for license file | 
 **file** | **file**| license file | 

### Return type

void (empty response body)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_licenses_trial_post**
> v1beta2_licenses_trial_post(trial)

create a trial license and start to use Timeplus

create a trial license and start to use Timeplus

### Example
```python
from __future__ import print_function
import time
import swagger_client
from swagger_client.rest import ApiException
from pprint import pprint

# create an instance of the API class
api_instance = swagger_client.LicenseV1beta2Api()
trial = swagger_client.StartTrialRequest() # StartTrialRequest | start trial parameters

try:
    # create a trial license and start to use Timeplus
    api_instance.v1beta2_licenses_trial_post(trial)
except ApiException as e:
    print("Exception when calling LicenseV1beta2Api->v1beta2_licenses_trial_post: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **trial** | [**StartTrialRequest**](StartTrialRequest.md)| start trial parameters | 

### Return type

void (empty response body)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_licenses_usage_get**
> list[LicenseUsageDataPoint] v1beta2_licenses_usage_get()

get the usage history

get the usage history. Note: The usage data will be available after the license has been active for at least 4 hours.

### Example
```python
from __future__ import print_function
import time
import swagger_client
from swagger_client.rest import ApiException
from pprint import pprint

# create an instance of the API class
api_instance = swagger_client.LicenseV1beta2Api()

try:
    # get the usage history
    api_response = api_instance.v1beta2_licenses_usage_get()
    pprint(api_response)
except ApiException as e:
    print("Exception when calling LicenseV1beta2Api->v1beta2_licenses_usage_get: %s\n" % e)
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**list[LicenseUsageDataPoint]**](LicenseUsageDataPoint.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_licenses_validations_get**
> list[ValidationResult] v1beta2_licenses_validations_get()

get license validation result

get license validation result. Note: The validation results will be available after the license has been active for at least 4 hours.

### Example
```python
from __future__ import print_function
import time
import swagger_client
from swagger_client.rest import ApiException
from pprint import pprint

# create an instance of the API class
api_instance = swagger_client.LicenseV1beta2Api()

try:
    # get license validation result
    api_response = api_instance.v1beta2_licenses_validations_get()
    pprint(api_response)
except ApiException as e:
    print("Exception when calling LicenseV1beta2Api->v1beta2_licenses_validations_get: %s\n" % e)
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**list[ValidationResult]**](ValidationResult.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

