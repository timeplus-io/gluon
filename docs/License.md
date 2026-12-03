# License

## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**created_by** | **str** | The ID of the user who uploads the license | 
**entitlements** | [**list[LicenseEntitlement]**](LicenseEntitlement.md) | Only available when &#x60;is_trial&#x60; is false | [optional] 
**expiry** | **str** | The expiration date of the license. There is no &#x60;expiry&#x60; field if it is a perpetual license. | [optional] 
**is_trial** | **bool** | Whether this is a trial license or not | 
**issued** | **str** | The date time when this license is issued | 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


