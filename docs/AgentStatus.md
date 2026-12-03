# AgentStatus

## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**base_url_set** | **bool** | BaseURLSet reports whether the resolved chat configuration has a base_url — which, since #2214 defaults base_url for api_type \&quot;openai\&quot;, is true for most tenants regardless of whether an operator configured anything at all. Kept for API compatibility; prefer Configured to decide whether the tenant can actually chat. | [optional] 
**config_error** | **str** | ConfigError reports that the stored chat configuration exists but could not be read — in practice, that its encrypted api_key would not open under the current key (#2207). Typically the key changed between seal and read: NEUTRON_ENCRYPTION_KEY was set after values were sealed under the built-in default key (or changed outright), or, before #2249, the auto-generated key file died with its container. The recovery is always the same: re-enter the credential so it reseals under the current key.  Without this field the failure is indistinguishable from \&quot;nobody ever configured the agent\&quot;: every other field here degrades to its zero value, so the console would render its first-time setup prompt at an operator whose configuration is present but unreadable. The fix is to re-enter the credential, which that prompt does not say. | [optional] 
**configured** | **bool** | Configured reports whether the tenant&#39;s resolved chat configuration has everything Chat needs to run a turn (the same check requireConfigured applies: base_url AND model both present). This is the field that answers \&quot;can this tenant chat right now\&quot;, and is what callers — including the console&#39;s setup call-to-action — should gate on instead of BaseURLSet. | [optional] 
**enabled** | **bool** |  | [optional] 
**model** | **str** |  | [optional] 
**provisioned** | **bool** |  | [optional] 
**write_mode** | **str** | WriteMode reports what SQL the agent may execute — \&quot;readonly\&quot; or \&quot;unrestricted\&quot; (#2216). Surfaced so the console can show that the agent is able to modify the workspace: \&quot;can this thing drop my streams?\&quot; should not require reading a config file on the server. | [optional] 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


