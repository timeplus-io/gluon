# MaterializedView

## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**columns** | [**list[ColumnsResp]**](ColumnsResp.md) | The columns in the view | 
**cpu** | **int** | CPU ultilization. 10000 &#x3D; 1 core. | [optional] 
**create_query** | **str** |  | 
**created_at** | **str** |  | [optional] 
**created_by** | [**Owner**](Owner.md) |  | [optional] 
**description** | **str** |  | 
**is_elastic** | **bool** | Whether the MV is a scheduled/elastic MV. | [optional] 
**lagging** | **int** | Total lagging of the leader node. Empty if the leader node is unknown. | [optional] 
**last_error_message** | **str** |  | [optional] 
**last_updated_at** | **str** |  | [optional] 
**last_updated_by** | [**Owner**](Owner.md) |  | [optional] 
**leader_node** | **int** | The node ID of the leader. Empty if the leader node is unknown. | [optional] 
**logstore_retention_bytes** | **int** | The max size a materialized view can grow. Any non-positive value means unlimited size. | 
**logstore_retention_ms** | **int** | The max time the data can be retained in the materialized view. Any non-positive value means unlimited time. | 
**memory** | **int** | Total memory used by this MV on the leader node. Empty if the leader node is unknown. | [optional] 
**name** | **str** |  | 
**query** | **str** | Deprecated. Use &#x60;create_query&#x60; instead. | 
**status** | **str** | Status of the MV. It will be just the status of the leader node. If leader node is unknown, the status will be either \&quot;Error\&quot; or empty. | [optional] 
**status_ts** | **int** | The unix timestamp (in millisecond) when the status is calculated. | [optional] 
**target_stream** | **str** |  | 
**ttl_expression** | **str** |  | 
**uuid** | **str** |  | 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


