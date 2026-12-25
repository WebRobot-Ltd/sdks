# TenantAwaitResolutionRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**timeout_ms** | **int** |  | [optional] 

## Example

```python
from webrobot.models.tenant_await_resolution_request import TenantAwaitResolutionRequest

# TODO update the JSON string below
json = "{}"
# create an instance of TenantAwaitResolutionRequest from a JSON string
tenant_await_resolution_request_instance = TenantAwaitResolutionRequest.from_json(json)
# print the JSON string representation of the object
print(TenantAwaitResolutionRequest.to_json())

# convert the object into a dict
tenant_await_resolution_request_dict = tenant_await_resolution_request_instance.to_dict()
# create an instance of TenantAwaitResolutionRequest from a dict
tenant_await_resolution_request_from_dict = TenantAwaitResolutionRequest.from_dict(tenant_await_resolution_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


