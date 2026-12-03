# Sink

## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**created_at** | **str** |  | [optional] 
**created_by** | [**Owner**](Owner.md) |  | [optional] 
**description** | **str** |  | 
**id** | **str** |  | 
**last_updated_at** | **str** |  | [optional] 
**last_updated_by** | [**Owner**](Owner.md) |  | [optional] 
**message** | **str** |  | 
**name** | **str** |  | 
**plan** | [**SQLAnalyzeResult**](SQLAnalyzeResult.md) |  | [optional] 
**properties** | **dict(str, object)** |  | 
**query** | **str** |  | 
**status** | **str** | The status of the sink: * running: the sink is up and running. * stopped: the underlying materialized view of the sink is paused. * error: the sink pipeline in timeplus connector is not running due to error. * unknown: the status of the sink cannot be fetched at the moment. | 
**type** | **str** |  | 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


