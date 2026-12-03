# AgentRedactedChatConfig

## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**api_key** | **str** |  | [optional] 
**api_key_set** | **bool** |  | [optional] 
**api_type** | **str** | APIType selects the wire protocol: \&quot;openai\&quot; (Chat Completions, the default) or \&quot;anthropic\&quot; (the Messages API, #2228).  It is not cosmetic, and on Amazon Bedrock it is not a free choice: Claude models expose ONLY the Messages API there, and the gpt-oss family exposes only Chat Completions. Picking the wrong one gets a 400 naming the API, not a fallback.  BaseURL differs per api_type on the SAME Bedrock deployment, which is the easiest thing to get wrong here:   openai:    https://bedrock-mantle.&lt;region&gt;.api.aws/v1  anthropic: https://bedrock-mantle.&lt;region&gt;.api.aws/anthropic  Carrying the /v1 root over to \&quot;anthropic\&quot; yields /v1/v1/messages and a 404, because the Anthropic SDK appends \&quot;v1/messages\&quot; itself. | [optional] 
**approval_timeout_seconds** | **int** | ApprovalTimeoutSeconds bounds how long a write waits for a human decision in approval mode (#2230). It is a real ceiling: the blocked goroutine is the HTTP request&#39;s own and the server sets no timeouts, so something has to end the wait. | [optional] 
**base_url** | **str** |  | [optional] 
**config_error** | **str** | ConfigError, when set, reports that the stored api_key exists but cannot be decrypted under the current key (#2250) — the same condition Status.ConfigError reports, carried here so the settings form can load (with APIKeySet true and every readable field populated) and tell the operator to re-enter the credential instead of failing the whole fetch. | [optional] 
**max_iterations** | **int** |  | [optional] 
**max_tokens** | **int** |  | [optional] 
**memory_enabled** | **bool** | MemoryEnabled turns the durable cross-conversation memory (#2259) on or off for the tenant: the five memory tools, and the memory index in the system prompt. Off, existing memories stay listable/deletable via the management API. A pointer so that an explicit false survives defaulting — a plain bool&#39;s zero value would flip back to the default (true) on every read. | [optional] 
**memory_recall_limit** | **int** | MemoryRecallLimit caps how many memory titles the system prompt&#39;s memory index carries per turn — the token-cost/recall-quality trade-off, which is deployment-specific (spec M4). | [optional] 
**model** | **str** |  | [optional] 
**skill_recall_limit** | **int** | SkillRecallLimit caps how many skills the system prompt&#39;s skills index carries per turn (spec S6). | [optional] 
**sql_max_rows** | **int** |  | [optional] 
**sql_timeout_ms** | **int** |  | [optional] 
**timeout** | **int** |  | [optional] 
**tool_result_max_bytes** | **int** |  | [optional] 
**turn_token_budget** | **int** |  | [optional] 
**write_mode** | **str** | WriteMode is what SQL the agent may execute: \&quot;readonly\&quot; (default) or \&quot;unrestricted\&quot;. Persisted with the rest of the chat config so an admin can change it from the console; the boot flag seeds the initial value the same way it seeds api_type/base_url/model. | [optional] 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


