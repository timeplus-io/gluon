# AgentConfigTestResultChecks

## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**error** | **str** |  | [optional] 
**finish_reason** | **str** | FinishReason is why the model stopped, normalized as on the chat stream&#39;s done event (#2337): \&quot;length\&quot;, \&quot;refusal\&quot;, \&quot;content_filter\&quot;, or empty for an ordinary stop. Set whenever the stream reached its end. It is what tells \&quot;ran out of max_tokens while thinking\&quot; apart from \&quot;cannot call tools\&quot; (#2363), so the console can render a config remedy rather than a model verdict. | [optional] 
**reachable** | **bool** | Reachable means a response was obtained, NOT that it was a good one: an endpoint that answers HTTP 401 or 400 is reachable, and saying otherwise points the operator at the network when the problem is the configuration (#2227). Only a failure to get any response — DNS, TLS, refused, timeout — makes this false. | [optional] 
**status_code** | **int** | StatusCode is the HTTP status the endpoint rejected the probe with, present only in that case. Absent both when the endpoint could not be reached and when it accepted the request, so its presence is precisely the \&quot;reached it, it said no\&quot; state. | [optional] 
**tool_calling** | **bool** | ToolCalling is meaningful only when the probe request was actually evaluated. When StatusCode is set, the request was rejected before any model saw it, so a false here means \&quot;not determined\&quot;, not \&quot;the model cannot call tools\&quot;. | [optional] 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


