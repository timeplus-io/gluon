# AgentCompletionRequest

## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**app_id** | **str** | AppID names the caller in the usage log. | [optional] 
**max_tokens** | **int** | MaxTokens caps the answer. Zero, or anything above the workspace&#39;s configured max_tokens, means the configured value. | [optional] 
**messages** | [**list[AgentCompletionMessage]**](AgentCompletionMessage.md) | Messages is the conversation to complete; it starts and ends with a user message. | [optional] 
**system** | **str** | System is an optional system prompt. | [optional] 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


