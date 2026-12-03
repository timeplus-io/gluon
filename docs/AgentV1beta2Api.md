# swagger_client.AgentV1beta2Api

All URIs are relative to *http://localhost:8000/default/api*

Method | HTTP request | Description
------------- | ------------- | -------------
[**v1beta2_agent_approvals_id_decide_post**](AgentV1beta2Api.md#v1beta2_agent_approvals_id_decide_post) | **POST** /v1beta2/agent/approvals/{id}/decide | decide a pending Data Agent write approval
[**v1beta2_agent_artifacts_get**](AgentV1beta2Api.md#v1beta2_agent_artifacts_get) | **GET** /v1beta2/agent/artifacts | list files the Data Agent produced
[**v1beta2_agent_artifacts_id_content_get**](AgentV1beta2Api.md#v1beta2_agent_artifacts_id_content_get) | **GET** /v1beta2/agent/artifacts/{id}/content | download an artifact
[**v1beta2_agent_artifacts_id_delete**](AgentV1beta2Api.md#v1beta2_agent_artifacts_id_delete) | **DELETE** /v1beta2/agent/artifacts/{id} | delete an artifact
[**v1beta2_agent_artifacts_id_get**](AgentV1beta2Api.md#v1beta2_agent_artifacts_id_get) | **GET** /v1beta2/agent/artifacts/{id} | get one artifact&#39;s metadata
[**v1beta2_agent_chat_post**](AgentV1beta2Api.md#v1beta2_agent_chat_post) | **POST** /v1beta2/agent/chat | run a Data Agent chat turn
[**v1beta2_agent_complete_post**](AgentV1beta2Api.md#v1beta2_agent_complete_post) | **POST** /v1beta2/agent/complete | get one answer from the workspace&#39;s model
[**v1beta2_agent_config_chat_put**](AgentV1beta2Api.md#v1beta2_agent_config_chat_put) | **PUT** /v1beta2/agent/config/chat | update the Data Agent chat configuration
[**v1beta2_agent_config_get**](AgentV1beta2Api.md#v1beta2_agent_config_get) | **GET** /v1beta2/agent/config | get the Data Agent chat configuration
[**v1beta2_agent_config_test_post**](AgentV1beta2Api.md#v1beta2_agent_config_test_post) | **POST** /v1beta2/agent/config/test | test a candidate Data Agent chat configuration
[**v1beta2_agent_conversations_get**](AgentV1beta2Api.md#v1beta2_agent_conversations_get) | **GET** /v1beta2/agent/conversations | list the Data Agent conversations
[**v1beta2_agent_conversations_id_delete**](AgentV1beta2Api.md#v1beta2_agent_conversations_id_delete) | **DELETE** /v1beta2/agent/conversations/{id} | delete a Data Agent conversation
[**v1beta2_agent_conversations_id_get**](AgentV1beta2Api.md#v1beta2_agent_conversations_id_get) | **GET** /v1beta2/agent/conversations/{id} | get a Data Agent conversation
[**v1beta2_agent_conversations_id_patch**](AgentV1beta2Api.md#v1beta2_agent_conversations_id_patch) | **PATCH** /v1beta2/agent/conversations/{id} | rename a Data Agent conversation
[**v1beta2_agent_conversations_id_stop_post**](AgentV1beta2Api.md#v1beta2_agent_conversations_id_stop_post) | **POST** /v1beta2/agent/conversations/{id}/stop | stop the turn running in a Data Agent conversation
[**v1beta2_agent_mcp_servers_get**](AgentV1beta2Api.md#v1beta2_agent_mcp_servers_get) | **GET** /v1beta2/agent/mcp/servers | list the Data Agent&#39;s MCP servers
[**v1beta2_agent_mcp_servers_id_delete**](AgentV1beta2Api.md#v1beta2_agent_mcp_servers_id_delete) | **DELETE** /v1beta2/agent/mcp/servers/{id} | disconnect an MCP server
[**v1beta2_agent_mcp_servers_id_get**](AgentV1beta2Api.md#v1beta2_agent_mcp_servers_id_get) | **GET** /v1beta2/agent/mcp/servers/{id} | get one MCP server
[**v1beta2_agent_mcp_servers_id_put**](AgentV1beta2Api.md#v1beta2_agent_mcp_servers_id_put) | **PUT** /v1beta2/agent/mcp/servers/{id} | update an MCP server
[**v1beta2_agent_mcp_servers_post**](AgentV1beta2Api.md#v1beta2_agent_mcp_servers_post) | **POST** /v1beta2/agent/mcp/servers | connect an MCP server
[**v1beta2_agent_mcp_servers_test_post**](AgentV1beta2Api.md#v1beta2_agent_mcp_servers_test_post) | **POST** /v1beta2/agent/mcp/servers/test | test an MCP server configuration
[**v1beta2_agent_memories_get**](AgentV1beta2Api.md#v1beta2_agent_memories_get) | **GET** /v1beta2/agent/memories | list the Data Agent&#39;s memories
[**v1beta2_agent_memories_id_delete**](AgentV1beta2Api.md#v1beta2_agent_memories_id_delete) | **DELETE** /v1beta2/agent/memories/{id} | delete a Data Agent memory
[**v1beta2_agent_skills_get**](AgentV1beta2Api.md#v1beta2_agent_skills_get) | **GET** /v1beta2/agent/skills | list the Data Agent&#39;s skills
[**v1beta2_agent_skills_id_approve_post**](AgentV1beta2Api.md#v1beta2_agent_skills_id_approve_post) | **POST** /v1beta2/agent/skills/{id}/approve | approve a Data Agent skill&#39;s pending draft (admin)
[**v1beta2_agent_skills_id_delete**](AgentV1beta2Api.md#v1beta2_agent_skills_id_delete) | **DELETE** /v1beta2/agent/skills/{id} | delete a Data Agent skill
[**v1beta2_agent_skills_id_get**](AgentV1beta2Api.md#v1beta2_agent_skills_id_get) | **GET** /v1beta2/agent/skills/{id} | get one Data Agent skill with its files
[**v1beta2_agent_skills_id_put**](AgentV1beta2Api.md#v1beta2_agent_skills_id_put) | **PUT** /v1beta2/agent/skills/{id} | update a Data Agent skill
[**v1beta2_agent_skills_id_upgrade_post**](AgentV1beta2Api.md#v1beta2_agent_skills_id_upgrade_post) | **POST** /v1beta2/agent/skills/{id}/upgrade | upgrade a Data Agent skill from its recorded GitHub source
[**v1beta2_agent_skills_install_post**](AgentV1beta2Api.md#v1beta2_agent_skills_install_post) | **POST** /v1beta2/agent/skills/install | install or upgrade a Data Agent skill from a package
[**v1beta2_agent_skills_post**](AgentV1beta2Api.md#v1beta2_agent_skills_post) | **POST** /v1beta2/agent/skills | create a Data Agent skill
[**v1beta2_agent_status_get**](AgentV1beta2Api.md#v1beta2_agent_status_get) | **GET** /v1beta2/agent/status | get the status of the Data Agent
[**v1beta2_agent_tasks_get**](AgentV1beta2Api.md#v1beta2_agent_tasks_get) | **GET** /v1beta2/agent/tasks | list the Data Agent&#39;s background tasks
[**v1beta2_agent_tasks_id_delete**](AgentV1beta2Api.md#v1beta2_agent_tasks_id_delete) | **DELETE** /v1beta2/agent/tasks/{id} | delete a Data Agent background task
[**v1beta2_agent_tasks_id_put**](AgentV1beta2Api.md#v1beta2_agent_tasks_id_put) | **PUT** /v1beta2/agent/tasks/{id} | update a Data Agent background task
[**v1beta2_agent_tasks_id_run_post**](AgentV1beta2Api.md#v1beta2_agent_tasks_id_run_post) | **POST** /v1beta2/agent/tasks/{id}/run | run a Data Agent background task now
[**v1beta2_agent_tasks_id_runs_get**](AgentV1beta2Api.md#v1beta2_agent_tasks_id_runs_get) | **GET** /v1beta2/agent/tasks/{id}/runs | list a background task&#39;s run history
[**v1beta2_agent_tasks_post**](AgentV1beta2Api.md#v1beta2_agent_tasks_post) | **POST** /v1beta2/agent/tasks | create a Data Agent background task


# **v1beta2_agent_approvals_id_decide_post**
> v1beta2_agent_approvals_id_decide_post(id, body)

decide a pending Data Agent write approval

Approve or deny a write the agent proposed while running in approval mode. Only the owner of the conversation may decide.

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
api_instance = swagger_client.AgentV1beta2Api(swagger_client.ApiClient(configuration))
id = 'id_example' # str | approval id
body = swagger_client.V1beta2AgentDecideApprovalRequest() # V1beta2AgentDecideApprovalRequest | decision

try:
    # decide a pending Data Agent write approval
    api_instance.v1beta2_agent_approvals_id_decide_post(id, body)
except ApiException as e:
    print("Exception when calling AgentV1beta2Api->v1beta2_agent_approvals_id_decide_post: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| approval id | 
 **body** | [**V1beta2AgentDecideApprovalRequest**](V1beta2AgentDecideApprovalRequest.md)| decision | 

### Return type

void (empty response body)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_agent_artifacts_get**
> list[ArtifactArtifact] v1beta2_agent_artifacts_get(conversation_id=conversation_id)

list files the Data Agent produced

List artifacts (#2333) — files a Python UDF wrote into neutron._timeplus_agent_artifacts. Non-admin callers receive their own; admins receive everyone's. Metadata only; fetch the bytes from /agent/artifacts/{id}/content.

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
api_instance = swagger_client.AgentV1beta2Api(swagger_client.ApiClient(configuration))
conversation_id = 'conversation_id_example' # str | only artifacts stamped with this conversation id (optional)

try:
    # list files the Data Agent produced
    api_response = api_instance.v1beta2_agent_artifacts_get(conversation_id=conversation_id)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling AgentV1beta2Api->v1beta2_agent_artifacts_get: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **conversation_id** | **str**| only artifacts stamped with this conversation id | [optional] 

### Return type

[**list[ArtifactArtifact]**](ArtifactArtifact.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_agent_artifacts_id_content_get**
> file v1beta2_agent_artifacts_id_content_get(id)

download an artifact

Streams the stored bytes as an attachment with the stored MIME type. This is the only path that carries the bytes intact — the JSON query endpoints rewrite non-UTF-8 content. 413 when the stored size exceeds the download ceiling.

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
api_instance = swagger_client.AgentV1beta2Api(swagger_client.ApiClient(configuration))
id = 'id_example' # str | artifact id

try:
    # download an artifact
    api_response = api_instance.v1beta2_agent_artifacts_id_content_get(id)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling AgentV1beta2Api->v1beta2_agent_artifacts_id_content_get: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| artifact id | 

### Return type

[**file**](file.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/octet-stream

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_agent_artifacts_id_delete**
> v1beta2_agent_artifacts_id_delete(id)

delete an artifact

Permanently deletes one artifact the caller owns (admins: any).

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
api_instance = swagger_client.AgentV1beta2Api(swagger_client.ApiClient(configuration))
id = 'id_example' # str | artifact id

try:
    # delete an artifact
    api_instance.v1beta2_agent_artifacts_id_delete(id)
except ApiException as e:
    print("Exception when calling AgentV1beta2Api->v1beta2_agent_artifacts_id_delete: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| artifact id | 

### Return type

void (empty response body)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_agent_artifacts_id_get**
> ArtifactArtifact v1beta2_agent_artifacts_id_get(id)

get one artifact's metadata

Metadata of one artifact the caller owns (admins: any). The bytes are at /agent/artifacts/{id}/content.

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
api_instance = swagger_client.AgentV1beta2Api(swagger_client.ApiClient(configuration))
id = 'id_example' # str | artifact id

try:
    # get one artifact's metadata
    api_response = api_instance.v1beta2_agent_artifacts_id_get(id)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling AgentV1beta2Api->v1beta2_agent_artifacts_id_get: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| artifact id | 

### Return type

[**ArtifactArtifact**](ArtifactArtifact.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_agent_chat_post**
> str v1beta2_agent_chat_post(chat)

run a Data Agent chat turn

Run one chat turn and stream the result back with server-sent events. The event names are: * `meta`: the conversation id and the sequence number of the user message. Always the first frame. * `thinking` / `token`: incremental assistant text. * `tool_call` / `tool_result`: a tool the agent invoked and what it returned. * `done`: the turn finished cleanly, carrying the token usage. Terminal. * `error`: the turn failed. Terminal. It may also follow a `done` when the turn itself succeeded but its result could not be persisted.  The stream carries a `: ping` SSE comment frame every 15s as a keepalive against proxy idle timeouts; EventSource/fetch-event-source clients never surface them.  Failures detected before the stream starts (e.g. the chat LLM is not configured) are reported as a plain JSON error instead, with no SSE frames.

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
api_instance = swagger_client.AgentV1beta2Api(swagger_client.ApiClient(configuration))
chat = swagger_client.AgentChatRequest() # AgentChatRequest | chat request parameters

try:
    # run a Data Agent chat turn
    api_response = api_instance.v1beta2_agent_chat_post(chat)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling AgentV1beta2Api->v1beta2_agent_chat_post: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **chat** | [**AgentChatRequest**](AgentChatRequest.md)| chat request parameters | 

### Return type

**str**

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: text/event-stream

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_agent_complete_post**
> str v1beta2_agent_complete_post(completion)

get one answer from the workspace's model

Make one model call with exactly the messages in the request and stream the answer back with server-sent events. Meant for app pages and other callers that need a single answer rather than a Tabby turn: no tools are offered to the model, nothing from Tabby (memory, skills, its system prompt) is added, and nothing is stored — no conversation is created. The call always uses the workspace's saved chat model configuration; `GET /agent/status` (`configured`, `model`) tells a caller whether it can work. The event names are: * `thinking` / `token`: incremental text. * `done`: the answer finished, carrying `tokens_in`, `tokens_out` and, when it was not an ordinary stop, `finish_reason` (`length` also sets `truncated`). Terminal. * `error`: the call failed after streaming started. Terminal.  The stream starts as soon as the model endpoint accepts the request, and from then on carries a `: ping` SSE comment frame every 15s as a keepalive, including while the model is still silent. Failures detected before that are reported as a plain JSON error instead, with no SSE frames.  Limits: the body may be at most 1 MiB; the estimated input (about 4 bytes per token) must fit the configured `turn_token_budget`; `max_tokens` above the configured value is lowered to it; a user may have at most 2 calls in progress at a time (429 otherwise).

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
api_instance = swagger_client.AgentV1beta2Api(swagger_client.ApiClient(configuration))
completion = swagger_client.AgentCompletionRequest() # AgentCompletionRequest | completion request

try:
    # get one answer from the workspace's model
    api_response = api_instance.v1beta2_agent_complete_post(completion)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling AgentV1beta2Api->v1beta2_agent_complete_post: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **completion** | [**AgentCompletionRequest**](AgentCompletionRequest.md)| completion request | 

### Return type

**str**

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: text/event-stream

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_agent_config_chat_put**
> AgentRedactedChatConfig v1beta2_agent_config_chat_put(config)

update the Data Agent chat configuration

Update the chat LLM configuration of the current tenant. Fields omitted from the body (or left at their zero value) keep their current values — resolution matches `POST /agent/config/test`: the stored configuration first, then the boot-time seed. In particular a blank `api_key` preserves the stored one, and an omitted `write_mode` keeps the stored mode (send `readonly` explicitly to de-escalate). To reset a numeric field to its built-in default, send that default explicitly; `base_url` re-resolves to the new vendor's default when `api_type` is switched without one. Once set, `model` and `api_key` cannot be cleared through this endpoint. Returns the redacted configuration that was persisted.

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
api_instance = swagger_client.AgentV1beta2Api(swagger_client.ApiClient(configuration))
config = swagger_client.AgentChatConfig() # AgentChatConfig | chat configuration

try:
    # update the Data Agent chat configuration
    api_response = api_instance.v1beta2_agent_config_chat_put(config)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling AgentV1beta2Api->v1beta2_agent_config_chat_put: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **config** | [**AgentChatConfig**](AgentChatConfig.md)| chat configuration | 

### Return type

[**AgentRedactedChatConfig**](AgentRedactedChatConfig.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_agent_config_get**
> AgentRedactedChatConfig v1beta2_agent_config_get()

get the Data Agent chat configuration

Get the chat LLM configuration of the current tenant. The API key is never returned: `api_key` is always empty and `api_key_set` reports whether one is stored. A stored credential that cannot be decrypted (e.g. the encryption key changed) is NOT an error: the call still returns 200 with every readable field, `api_key_set` true, and the reason in `config_error` — re-entering the API key via `PUT /agent/config/chat` recovers. Only a failure to read the configuration store itself is a 500.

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
api_instance = swagger_client.AgentV1beta2Api(swagger_client.ApiClient(configuration))

try:
    # get the Data Agent chat configuration
    api_response = api_instance.v1beta2_agent_config_get()
    pprint(api_response)
except ApiException as e:
    print("Exception when calling AgentV1beta2Api->v1beta2_agent_config_get: %s\n" % e)
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**AgentRedactedChatConfig**](AgentRedactedChatConfig.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_agent_config_test_post**
> AgentConfigTestResult v1beta2_agent_config_test_post(config)

test a candidate Data Agent chat configuration

Probe a candidate chat LLM configuration before saving it: check that the endpoint is reachable and that the configured model supports tool calling, which the ReAct loop requires. Fields omitted from the candidate fall back to the tenant's stored configuration, then to the boot-time seed, exactly like `PUT /config/chat` — in particular a blank `api_key` reuses the stored key rather than requiring it to be re-entered. Nothing is persisted, and the api_key is never echoed back in the response. Endpoint problems (unreachable, no tool-calling support) are reported in the 200 response body's `checks`, not as an HTTP error.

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
api_instance = swagger_client.AgentV1beta2Api(swagger_client.ApiClient(configuration))
config = swagger_client.AgentChatConfig() # AgentChatConfig | candidate chat configuration

try:
    # test a candidate Data Agent chat configuration
    api_response = api_instance.v1beta2_agent_config_test_post(config)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling AgentV1beta2Api->v1beta2_agent_config_test_post: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **config** | [**AgentChatConfig**](AgentChatConfig.md)| candidate chat configuration | 

### Return type

[**AgentConfigTestResult**](AgentConfigTestResult.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_agent_conversations_get**
> list[AgentConversation] v1beta2_agent_conversations_get()

list the Data Agent conversations

List the conversations of the current user, most recently updated first.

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
api_instance = swagger_client.AgentV1beta2Api(swagger_client.ApiClient(configuration))

try:
    # list the Data Agent conversations
    api_response = api_instance.v1beta2_agent_conversations_get()
    pprint(api_response)
except ApiException as e:
    print("Exception when calling AgentV1beta2Api->v1beta2_agent_conversations_get: %s\n" % e)
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**list[AgentConversation]**](AgentConversation.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_agent_conversations_id_delete**
> v1beta2_agent_conversations_id_delete(id)

delete a Data Agent conversation

Delete a conversation of the current user. The conversation and its messages are soft-deleted.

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
api_instance = swagger_client.AgentV1beta2Api(swagger_client.ApiClient(configuration))
id = 'id_example' # str | conversation ID

try:
    # delete a Data Agent conversation
    api_instance.v1beta2_agent_conversations_id_delete(id)
except ApiException as e:
    print("Exception when calling AgentV1beta2Api->v1beta2_agent_conversations_id_delete: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| conversation ID | 

### Return type

void (empty response body)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_agent_conversations_id_get**
> AgentConversationDetail v1beta2_agent_conversations_id_get(id, since=since, until=until, after_seq=after_seq, before_seq=before_seq, limit=limit)

get a Data Agent conversation

Get a conversation of the current user together with its messages. A conversation owned by somebody else is reported as not found.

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
api_instance = swagger_client.AgentV1beta2Api(swagger_client.ApiClient(configuration))
id = 'id_example' # str | conversation ID
since = 'since_example' # str | only messages at or after this time: RFC3339, or a duration such as 15m / 1h resolved against now (#2344) (optional)
until = 'until_example' # str | only messages before this RFC3339 time (optional)
after_seq = 56 # int | only messages with seq greater than this — the incremental-poll cursor (optional)
before_seq = 56 # int | only messages with seq less than this — the load-earlier cursor (optional)
limit = 56 # int | keep only the newest N messages of the window (1-5000) (optional)

try:
    # get a Data Agent conversation
    api_response = api_instance.v1beta2_agent_conversations_id_get(id, since=since, until=until, after_seq=after_seq, before_seq=before_seq, limit=limit)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling AgentV1beta2Api->v1beta2_agent_conversations_id_get: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| conversation ID | 
 **since** | **str**| only messages at or after this time: RFC3339, or a duration such as 15m / 1h resolved against now (#2344) | [optional] 
 **until** | **str**| only messages before this RFC3339 time | [optional] 
 **after_seq** | **int**| only messages with seq greater than this — the incremental-poll cursor | [optional] 
 **before_seq** | **int**| only messages with seq less than this — the load-earlier cursor | [optional] 
 **limit** | **int**| keep only the newest N messages of the window (1-5000) | [optional] 

### Return type

[**AgentConversationDetail**](AgentConversationDetail.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_agent_conversations_id_patch**
> v1beta2_agent_conversations_id_patch(id, conversation)

rename a Data Agent conversation

Set a new title for a conversation of the current user. The title is truncated to 80 characters and the conversation keeps its place in the recency-ordered list.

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
api_instance = swagger_client.AgentV1beta2Api(swagger_client.ApiClient(configuration))
id = 'id_example' # str | conversation ID
conversation = swagger_client.AgentRenameConversationRequest() # AgentRenameConversationRequest | rename request parameters

try:
    # rename a Data Agent conversation
    api_instance.v1beta2_agent_conversations_id_patch(id, conversation)
except ApiException as e:
    print("Exception when calling AgentV1beta2Api->v1beta2_agent_conversations_id_patch: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| conversation ID | 
 **conversation** | [**AgentRenameConversationRequest**](AgentRenameConversationRequest.md)| rename request parameters | 

### Return type

void (empty response body)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_agent_conversations_id_stop_post**
> AgentStopConversationResponse v1beta2_agent_conversations_id_stop_post(id)

stop the turn running in a Data Agent conversation

Ask the turn currently running in one of the current user's conversations to stop, on whichever appserver replica holds it. The call returns at once: 202 when a turn was running and has been asked to stop, 200 when nothing was running. The stopped turn persists what it produced; re-read the conversation to see it.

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
api_instance = swagger_client.AgentV1beta2Api(swagger_client.ApiClient(configuration))
id = 'id_example' # str | conversation ID

try:
    # stop the turn running in a Data Agent conversation
    api_response = api_instance.v1beta2_agent_conversations_id_stop_post(id)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling AgentV1beta2Api->v1beta2_agent_conversations_id_stop_post: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| conversation ID | 

### Return type

[**AgentStopConversationResponse**](AgentStopConversationResponse.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_agent_mcp_servers_get**
> list[AgentMCPServerView] v1beta2_agent_mcp_servers_get()

list the Data Agent's MCP servers

External MCP servers connected to the agent (#2317), secrets redacted, with each server's last discovery state.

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
api_instance = swagger_client.AgentV1beta2Api(swagger_client.ApiClient(configuration))

try:
    # list the Data Agent's MCP servers
    api_response = api_instance.v1beta2_agent_mcp_servers_get()
    pprint(api_response)
except ApiException as e:
    print("Exception when calling AgentV1beta2Api->v1beta2_agent_mcp_servers_get: %s\n" % e)
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**list[AgentMCPServerView]**](AgentMCPServerView.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_agent_mcp_servers_id_delete**
> v1beta2_agent_mcp_servers_id_delete(id)

disconnect an MCP server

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
api_instance = swagger_client.AgentV1beta2Api(swagger_client.ApiClient(configuration))
id = 'id_example' # str | server id

try:
    # disconnect an MCP server
    api_instance.v1beta2_agent_mcp_servers_id_delete(id)
except ApiException as e:
    print("Exception when calling AgentV1beta2Api->v1beta2_agent_mcp_servers_id_delete: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| server id | 

### Return type

void (empty response body)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_agent_mcp_servers_id_get**
> AgentMCPServerView v1beta2_agent_mcp_servers_id_get(id)

get one MCP server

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
api_instance = swagger_client.AgentV1beta2Api(swagger_client.ApiClient(configuration))
id = 'id_example' # str | server id

try:
    # get one MCP server
    api_response = api_instance.v1beta2_agent_mcp_servers_id_get(id)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling AgentV1beta2Api->v1beta2_agent_mcp_servers_id_get: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| server id | 

### Return type

[**AgentMCPServerView**](AgentMCPServerView.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_agent_mcp_servers_id_put**
> AgentMCPServerView v1beta2_agent_mcp_servers_id_put(id, server)

update an MCP server

Merge semantics: omitted fields keep their stored value; a blank auth_secret keeps the stored secret. Admin only.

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
api_instance = swagger_client.AgentV1beta2Api(swagger_client.ApiClient(configuration))
id = 'id_example' # str | server id
server = swagger_client.AgentMCPServer() # AgentMCPServer | fields to change

try:
    # update an MCP server
    api_response = api_instance.v1beta2_agent_mcp_servers_id_put(id, server)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling AgentV1beta2Api->v1beta2_agent_mcp_servers_id_put: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| server id | 
 **server** | [**AgentMCPServer**](AgentMCPServer.md)| fields to change | 

### Return type

[**AgentMCPServerView**](AgentMCPServerView.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_agent_mcp_servers_post**
> AgentMCPServerView v1beta2_agent_mcp_servers_post(server)

connect an MCP server

Adds an external MCP server (streamable HTTP). auth_secret is encrypted at rest and never returned. Admin only.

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
api_instance = swagger_client.AgentV1beta2Api(swagger_client.ApiClient(configuration))
server = swagger_client.AgentMCPServer() # AgentMCPServer | server

try:
    # connect an MCP server
    api_response = api_instance.v1beta2_agent_mcp_servers_post(server)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling AgentV1beta2Api->v1beta2_agent_mcp_servers_post: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **server** | [**AgentMCPServer**](AgentMCPServer.md)| server | 

### Return type

[**AgentMCPServerView**](AgentMCPServerView.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_agent_mcp_servers_test_post**
> AgentMCPTestResult v1beta2_agent_mcp_servers_test_post(server)

test an MCP server configuration

Connects to the candidate (merged over the stored row when id is given, so a blank auth_secret reuses the stored one), lists its tools, and disconnects. Nothing is persisted.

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
api_instance = swagger_client.AgentV1beta2Api(swagger_client.ApiClient(configuration))
server = swagger_client.AgentMCPServer() # AgentMCPServer | candidate

try:
    # test an MCP server configuration
    api_response = api_instance.v1beta2_agent_mcp_servers_test_post(server)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling AgentV1beta2Api->v1beta2_agent_mcp_servers_test_post: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **server** | [**AgentMCPServer**](AgentMCPServer.md)| candidate | 

### Return type

[**AgentMCPTestResult**](AgentMCPTestResult.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_agent_memories_get**
> list[AgentMemory] v1beta2_agent_memories_get()

list the Data Agent's memories

List the agent's durable memories. Non-admin callers receive their own user-scoped memories plus every workspace-scoped memory; admins receive every memory in every scope, with `scope` and `created_by` identifying each row's origin.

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
api_instance = swagger_client.AgentV1beta2Api(swagger_client.ApiClient(configuration))

try:
    # list the Data Agent's memories
    api_response = api_instance.v1beta2_agent_memories_get()
    pprint(api_response)
except ApiException as e:
    print("Exception when calling AgentV1beta2Api->v1beta2_agent_memories_get: %s\n" % e)
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**list[AgentMemory]**](AgentMemory.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_agent_memories_id_delete**
> v1beta2_agent_memories_id_delete(id)

delete a Data Agent memory

Delete one of the agent's durable memories. Non-admin callers may delete only their own user-scoped memories; admins may delete any memory, workspace-scoped ones included. A memory that does not exist, or that the caller may not delete, is reported as not found.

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
api_instance = swagger_client.AgentV1beta2Api(swagger_client.ApiClient(configuration))
id = 'id_example' # str | memory ID

try:
    # delete a Data Agent memory
    api_instance.v1beta2_agent_memories_id_delete(id)
except ApiException as e:
    print("Exception when calling AgentV1beta2Api->v1beta2_agent_memories_id_delete: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| memory ID | 

### Return type

void (empty response body)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_agent_skills_get**
> list[AgentSkill] v1beta2_agent_skills_get()

list the Data Agent's skills

List saved skills in every status. Non-admin callers receive their own user-scoped skills plus every workspace-scoped skill (drafts included, so pending approvals are visible); admins receive every skill in every scope.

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
api_instance = swagger_client.AgentV1beta2Api(swagger_client.ApiClient(configuration))

try:
    # list the Data Agent's skills
    api_response = api_instance.v1beta2_agent_skills_get()
    pprint(api_response)
except ApiException as e:
    print("Exception when calling AgentV1beta2Api->v1beta2_agent_skills_get: %s\n" % e)
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**list[AgentSkill]**](AgentSkill.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_agent_skills_id_approve_post**
> AgentSkill v1beta2_agent_skills_id_approve_post(id)

approve a Data Agent skill's pending draft (admin)

Flip a workspace skill's pending draft live. Admin-only.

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
api_instance = swagger_client.AgentV1beta2Api(swagger_client.ApiClient(configuration))
id = 'id_example' # str | skill ID

try:
    # approve a Data Agent skill's pending draft (admin)
    api_response = api_instance.v1beta2_agent_skills_id_approve_post(id)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling AgentV1beta2Api->v1beta2_agent_skills_id_approve_post: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| skill ID | 

### Return type

[**AgentSkill**](AgentSkill.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_agent_skills_id_delete**
> v1beta2_agent_skills_id_delete(id)

delete a Data Agent skill

Soft-delete a skill. Non-admins may delete their own user-scoped skills and their own never-approved workspace drafts; admins may delete any skill. Anything else is reported as not found.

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
api_instance = swagger_client.AgentV1beta2Api(swagger_client.ApiClient(configuration))
id = 'id_example' # str | skill ID

try:
    # delete a Data Agent skill
    api_instance.v1beta2_agent_skills_id_delete(id)
except ApiException as e:
    print("Exception when calling AgentV1beta2Api->v1beta2_agent_skills_id_delete: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| skill ID | 

### Return type

void (empty response body)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_agent_skills_id_get**
> AgentSkillDetail v1beta2_agent_skills_id_get(id)

get one Data Agent skill with its files

Return a skill's manifest, the file contents of its served version (admins and the draft's author also receive the pending draft's files), and, for admins only, `versions`: every retained storage revision of the skill with when it was written, its file paths, the semver its SKILL.md frontmatter declares (if any), the pending draft flagged — the input for `rollback_to` (see PUT); `semver` on the detail is the served revision's — the input for a rollback (see PUT). Who wrote a past version is not recorded.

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
api_instance = swagger_client.AgentV1beta2Api(swagger_client.ApiClient(configuration))
id = 'id_example' # str | skill ID

try:
    # get one Data Agent skill with its files
    api_response = api_instance.v1beta2_agent_skills_id_get(id)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling AgentV1beta2Api->v1beta2_agent_skills_id_get: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| skill ID | 

### Return type

[**AgentSkillDetail**](AgentSkillDetail.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_agent_skills_id_put**
> AgentSkill v1beta2_agent_skills_id_put(id, skill)

update a Data Agent skill

Write a new version. Non-admins edit their own user skills and unapproved drafts directly; on an approved workspace skill their file changes are staged as a draft (description changes are rejected), replacing any previous pending draft — there is a single draft slot per skill, not a queue. Admins edit anything directly. status:\"active\" (re-activate an archived skill; version/draft_version/draft_by untouched — except a skill archived before it was ever approved, version 0, comes back \"draft\" instead, since there is still nothing for \"active\" to serve) or status:\"archived\" may be sent by an admin on any skill, and by a non-admin only on a skill in their own user scope (parity with DELETE and the archive_skill chat tool); a non-admin's status on a workspace skill, or any other value, is a 400. Admins may also pass pinned:true/false to pin the skill to the top of every user's prompt skills index (exempt from skill_recall_limit, still subject to the index byte ceiling) or unpin it; seeded built-in skills start pinned; pinned from a non-admin is a 400. Admins may also pass rollback_to:<n> ALONE to roll the skill back to an EARLIER retained version listed by GET (#2265): the served version is re-pointed, files refresh from that version's rows, the description from its SKILL.md frontmatter when it declares one, any pending draft is dropped, nothing is written to the file stream, and status/pinned stay as they are (an archived skill stays archived). rollback_to combined with any other field, from a non-admin, naming the served version itself or anything newer (drafts are published by approve, not by rollback), a version that does not exist or is incomplete, or on a skill that was never approved, is a 400. A later edit always gets a fresh version number above every retained one. Name and scope are immutable.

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
api_instance = swagger_client.AgentV1beta2Api(swagger_client.ApiClient(configuration))
id = 'id_example' # str | skill ID
skill = swagger_client.AgentSkillUpdate() # AgentSkillUpdate | changes

try:
    # update a Data Agent skill
    api_response = api_instance.v1beta2_agent_skills_id_put(id, skill)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling AgentV1beta2Api->v1beta2_agent_skills_id_put: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| skill ID | 
 **skill** | [**AgentSkillUpdate**](AgentSkillUpdate.md)| changes | 

### Return type

[**AgentSkill**](AgentSkill.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_agent_skills_id_upgrade_post**
> AgentSkillInstallResult v1beta2_agent_skills_id_upgrade_post(id, upgrade=upgrade)

upgrade a Data Agent skill from its recorded GitHub source

Re-fetch a GitHub-installed skill from the source recorded for its served version, optionally at a new `ref`, and apply it as the next version (same draft gating and `dry_run` semantics as install). Skills that were authored, seeded, or installed from an upload have nothing to re-fetch and answer 409 — re-upload the package instead.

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
api_instance = swagger_client.AgentV1beta2Api(swagger_client.ApiClient(configuration))
id = 'id_example' # str | skill ID
upgrade = swagger_client.AgentSkillUpgradeInput() # AgentSkillUpgradeInput | optional ref and dry_run (optional)

try:
    # upgrade a Data Agent skill from its recorded GitHub source
    api_response = api_instance.v1beta2_agent_skills_id_upgrade_post(id, upgrade=upgrade)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling AgentV1beta2Api->v1beta2_agent_skills_id_upgrade_post: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| skill ID | 
 **upgrade** | [**AgentSkillUpgradeInput**](AgentSkillUpgradeInput.md)| optional ref and dry_run | [optional] 

### Return type

[**AgentSkillInstallResult**](AgentSkillInstallResult.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_agent_skills_install_post**
> AgentSkillInstallResult v1beta2_agent_skills_install_post(install=install)

install or upgrade a Data Agent skill from a package

Install a skill from a directory upload, a zip package, or a public GitHub URL (#2329), or upgrade the live skill of the same name in the target scope. Send `application/json` for GitHub (`{url, ref?, scope?, description?, dry_run?}`) or `multipart/form-data` for uploads: text fields `scope`, `description`, `dry_run`, `kind`; a zip as the `package` file part; a directory as one file part per file named `file:<path relative to the picked directory>`. The skill's name always comes from `SKILL.md` frontmatter. `dry_run=true` resolves everything (name, action, warnings, ignored paths) and writes nothing. Non-admin workspace installs land as drafts pending approval, like `POST /agent/skills`.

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
api_instance = swagger_client.AgentV1beta2Api(swagger_client.ApiClient(configuration))
install = swagger_client.AgentSkillInstallInput() # AgentSkillInstallInput | GitHub install (JSON bodies only) (optional)

try:
    # install or upgrade a Data Agent skill from a package
    api_response = api_instance.v1beta2_agent_skills_install_post(install=install)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling AgentV1beta2Api->v1beta2_agent_skills_install_post: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **install** | [**AgentSkillInstallInput**](AgentSkillInstallInput.md)| GitHub install (JSON bodies only) | [optional] 

### Return type

[**AgentSkillInstallResult**](AgentSkillInstallResult.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_agent_skills_post**
> AgentSkill v1beta2_agent_skills_post(skill)

create a Data Agent skill

Create a multi-file skill. `files` maps paths (`SKILL.md`, `references/<name>`) to contents and must include `SKILL.md`. Non-admin workspace-scoped skills are created as drafts pending admin approval; user-scoped skills and admin workspace skills are active immediately.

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
api_instance = swagger_client.AgentV1beta2Api(swagger_client.ApiClient(configuration))
skill = swagger_client.AgentSkillInput() # AgentSkillInput | skill

try:
    # create a Data Agent skill
    api_response = api_instance.v1beta2_agent_skills_post(skill)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling AgentV1beta2Api->v1beta2_agent_skills_post: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **skill** | [**AgentSkillInput**](AgentSkillInput.md)| skill | 

### Return type

[**AgentSkill**](AgentSkill.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_agent_status_get**
> AgentStatus v1beta2_agent_status_get()

get the status of the Data Agent

Report whether the Data Agent is enabled, whether its backing streams have been provisioned, and which chat model is configured. `configured` reports whether the tenant can actually chat right now (base_url AND model both resolved) and is what a setup call-to-action should gate on. `base_url_set` is kept for compatibility but, since base_url defaults for api_type \"openai\", is true for most tenants regardless of whether an operator configured anything.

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
api_instance = swagger_client.AgentV1beta2Api(swagger_client.ApiClient(configuration))

try:
    # get the status of the Data Agent
    api_response = api_instance.v1beta2_agent_status_get()
    pprint(api_response)
except ApiException as e:
    print("Exception when calling AgentV1beta2Api->v1beta2_agent_status_get: %s\n" % e)
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**AgentStatus**](AgentStatus.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_agent_tasks_get**
> list[AgentTask] v1beta2_agent_tasks_get()

list the Data Agent's background tasks

List background tasks. Non-admin callers receive their own tasks; admins receive every task.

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
api_instance = swagger_client.AgentV1beta2Api(swagger_client.ApiClient(configuration))

try:
    # list the Data Agent's background tasks
    api_response = api_instance.v1beta2_agent_tasks_get()
    pprint(api_response)
except ApiException as e:
    print("Exception when calling AgentV1beta2Api->v1beta2_agent_tasks_get: %s\n" % e)
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**list[AgentTask]**](AgentTask.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_agent_tasks_id_delete**
> v1beta2_agent_tasks_id_delete(id)

delete a Data Agent background task

Soft-delete the task and drop its engine TASK (or trigger MV for data tasks). Owner or admin only.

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
api_instance = swagger_client.AgentV1beta2Api(swagger_client.ApiClient(configuration))
id = 'id_example' # str | task ID

try:
    # delete a Data Agent background task
    api_instance.v1beta2_agent_tasks_id_delete(id)
except ApiException as e:
    print("Exception when calling AgentV1beta2Api->v1beta2_agent_tasks_id_delete: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| task ID | 

### Return type

void (empty response body)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_agent_tasks_id_put**
> AgentTask v1beta2_agent_tasks_id_put(id, task)

update a Data Agent background task

Partial update: omitted fields are unchanged. A schedule/timezone/context change re-provisions the engine TASK (a trigger_sql change the trigger MV); `enabled` maps to pausing/resuming the schedule (dropping/recreating the MV for data tasks). Switching a task between scheduled and data-driven is rejected. Owner or admin only.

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
api_instance = swagger_client.AgentV1beta2Api(swagger_client.ApiClient(configuration))
id = 'id_example' # str | task ID
task = swagger_client.AgentTaskUpdate() # AgentTaskUpdate | fields to change

try:
    # update a Data Agent background task
    api_response = api_instance.v1beta2_agent_tasks_id_put(id, task)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling AgentV1beta2Api->v1beta2_agent_tasks_id_put: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| task ID | 
 **task** | [**AgentTaskUpdate**](AgentTaskUpdate.md)| fields to change | 

### Return type

[**AgentTask**](AgentTask.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_agent_tasks_id_run_post**
> AgentTaskRunStarted v1beta2_agent_tasks_id_run_post(id)

run a Data Agent background task now

Execute one headless run immediately (trigger `manual`). The run's outcome lands on the run record and in the task's conversation; a turn failure is reported there, not as an HTTP error.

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
api_instance = swagger_client.AgentV1beta2Api(swagger_client.ApiClient(configuration))
id = 'id_example' # str | task ID

try:
    # run a Data Agent background task now
    api_response = api_instance.v1beta2_agent_tasks_id_run_post(id)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling AgentV1beta2Api->v1beta2_agent_tasks_id_run_post: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| task ID | 

### Return type

[**AgentTaskRunStarted**](AgentTaskRunStarted.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_agent_tasks_id_runs_get**
> list[AgentTaskRun] v1beta2_agent_tasks_id_runs_get(id, limit=limit)

list a background task's run history

Newest first. Owner or admin only. `limit` caps the raw rows read (default 50, max 200).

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
api_instance = swagger_client.AgentV1beta2Api(swagger_client.ApiClient(configuration))
id = 'id_example' # str | task ID
limit = 56 # int | maximum runs to return (optional)

try:
    # list a background task's run history
    api_response = api_instance.v1beta2_agent_tasks_id_runs_get(id, limit=limit)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling AgentV1beta2Api->v1beta2_agent_tasks_id_runs_get: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| task ID | 
 **limit** | **int**| maximum runs to return | [optional] 

### Return type

[**list[AgentTaskRun]**](AgentTaskRun.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1beta2_agent_tasks_post**
> AgentTask v1beta2_agent_tasks_post(task)

create a Data Agent background task

Create a background task: a natural-language instruction fired either on a schedule (#2284 — cron with 1-minute granularity or a plain interval, plus a read-only context query whose pre-computed result seeds each run) or by streaming data (#2318 — a trigger_sql streaming SELECT whose emitted rows are batched into runs, rate-capped by min_gap_seconds). Provide exactly one of schedule/trigger_sql. The creator becomes the task's run-as identity; runs execute read-only.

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
api_instance = swagger_client.AgentV1beta2Api(swagger_client.ApiClient(configuration))
task = swagger_client.AgentTaskInput() # AgentTaskInput | task

try:
    # create a Data Agent background task
    api_response = api_instance.v1beta2_agent_tasks_post(task)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling AgentV1beta2Api->v1beta2_agent_tasks_post: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **task** | [**AgentTaskInput**](AgentTaskInput.md)| task | 

### Return type

[**AgentTask**](AgentTask.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

