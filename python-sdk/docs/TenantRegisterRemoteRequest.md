# TenantRegisterRemoteRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**session_id** | **str** |  | [optional] 
**mirror_base_url** | **str** |  | [optional] 
**execution_id** | **str** |  | [optional] 
**organization_id** | **str** |  | [optional] 
**expires_at_ms** | **int** |  | [optional] 

## Example

```python
from webrobot.models.tenant_register_remote_request import TenantRegisterRemoteRequest

# TODO update the JSON string below
json = "{}"
# create an instance of TenantRegisterRemoteRequest from a JSON string
tenant_register_remote_request_instance = TenantRegisterRemoteRequest.from_json(json)
# print the JSON string representation of the object
print(TenantRegisterRemoteRequest.to_json())

# convert the object into a dict
tenant_register_remote_request_dict = tenant_register_remote_request_instance.to_dict()
# create an instance of TenantRegisterRemoteRequest from a dict
tenant_register_remote_request_from_dict = TenantRegisterRemoteRequest.from_dict(tenant_register_remote_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


