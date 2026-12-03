# DashboardPanel

## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**description** | **str** |  | [optional] 
**id** | **str** |  | [optional] 
**position** | **dict(str, object)** | e.g. {\&quot;x\&quot;:0,\&quot;y\&quot;:0,\&quot;w\&quot;:6,\&quot;h\&quot;:2,\&quot;nextX\&quot;:6,\&quot;nextY\&quot;:2} | [optional] 
**title** | **str** |  | [optional] 
**viz_config** | **dict(str, object)** | The JSON configuration of the viz For chart, it is &#x60;{ \&quot;chartType\&quot;: \&quot;line\&quot;, \&quot;config\&quot;: { ... } }&#x60; (the Console&#39;s chartType/config shape; an older flat &#x60;{chartType, x, y}&#x60; form is upgraded by the Console on read) For markdown, it is &#x60;{ \&quot;favour\&quot;: \&quot;github\&quot;, ...  }&#x60; | [optional] 
**viz_content** | **str** | For chart, the viz_content is the SQL For markdown, the viz_content is the markdown itself | [optional] 
**viz_type** | **str** | e.g. &#x60;chart&#x60;, &#x60;markdown&#x60; | [optional] 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


