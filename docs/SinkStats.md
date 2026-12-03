# SinkStats

## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**cpu** | **int** | CPU ultilization. 10000 &#x3D; 1 core. | [optional] 
**earliest_event** | **str** |  | [optional] 
**errors** | [**list[StatsError]**](StatsError.md) | [DEPRECATED] It only contains the latest error of the pipeline | 
**failure_count** | **float** |  | 
**historical_data_bytes** | **int** |  | [optional] 
**is_elastic** | **bool** | Whether the MV is a scheduled/elastic MV. | [optional] 
**lagging** | **int** | Total lagging of the leader node. Empty if the leader node is unknown. | [optional] 
**last_error_message** | **str** |  | [optional] 
**latest_event** | **str** |  | [optional] 
**leader_node** | **int** | The node ID of the leader. Empty if the leader node is unknown. | [optional] 
**memory** | **int** | Total memory used by this MV on the leader node. Empty if the leader node is unknown. | [optional] 
**nodes** | [**list[MaterializedViewNode]**](MaterializedViewNode.md) |  | [optional] 
**row_count** | **int** |  | [optional] 
**status** | **str** | Status of the MV. It will be just the status of the leader node. If leader node is unknown, the status will be either \&quot;Error\&quot; or empty. | [optional] 
**status_ts** | **int** | The unix timestamp (in millisecond) when the status is calculated. | [optional] 
**streaming_data_bytes** | **int** |  | [optional] 
**success_count** | **float** |  | 
**throughput** | [**list[StatsThroughput]**](StatsThroughput.md) | [DEPRECATED] Each data point represents the average throughput for one minute | 
**uptime** | **float** | Number of milliseconds the pipeline has been running | 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


