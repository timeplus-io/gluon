# MaterializedViewNode

## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**checkpoint_size** | **int** | In Bytes | [optional] 
**cpu** | **int** | 10000 &#x3D; 1 core | [optional] 
**historical_data_bytes** | **int** |  | [optional] 
**lagging_status** | [**dict(str, ProtonMVLagging)**](ProtonMVLagging.md) |  | [optional] 
**last_error_message** | **str** |  | [optional] 
**last_error_message_ts** | **int** | The unix timestamp (in millisecond) when the last error is reported | [optional] 
**memory** | **int** | In GiB | [optional] 
**node_id** | **int** |  | 
**replication_status** | **dict(str, dict(str, object))** |  | [optional] 
**status** | **str** |  | [optional] 
**status_ts** | **int** | The unix timestamp (in millisecond) when the status is calculated | 
**streaming_data_bytes** | **int** |  | [optional] 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


