# AgentTaskInput

## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**context_sql** | **str** | Read-only SELECT whose pre-computed result seeds each scheduled run; not allowed on data tasks | [optional] 
**instruction** | **str** |  | 
**min_gap_seconds** | **int** | Data tasks: minimum seconds between runs (0 &#x3D; default 60) | [optional] 
**name** | **str** |  | 
**schedule** | **str** | Cron (\&quot;0 9 * * *\&quot;) or interval (\&quot;15m\&quot;). Exactly one of schedule/trigger_sql is required (enforced by the manager, #2318). | [optional] 
**timezone** | **str** | IANA timezone the cron schedule is evaluated in; defaults to UTC | [optional] 
**trigger_sql** | **str** | Streaming SELECT that makes this a data task (#2318): each emitted row is an event, batched into runs | [optional] 
**with_history** | **bool** | Replay prior runs (compacted) as context; default false — each run is stateless (#2292) | [optional] 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


