# TenantCmfStepRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**session_id** | **str** |  | [optional] 
**actions** | **List[Dict[str, object]]** |  | [optional] 
**type** | **str** |  | [optional] 
**selector** | **str** |  | [optional] 
**text** | **str** |  | [optional] 
**ms** | **object** |  | [optional] 

## Example

```python
from webrobot.models.tenant_cmf_step_request import TenantCmfStepRequest

# TODO update the JSON string below
json = "{}"
# create an instance of TenantCmfStepRequest from a JSON string
tenant_cmf_step_request_instance = TenantCmfStepRequest.from_json(json)
# print the JSON string representation of the object
print(TenantCmfStepRequest.to_json())

# convert the object into a dict
tenant_cmf_step_request_dict = tenant_cmf_step_request_instance.to_dict()
# create an instance of TenantCmfStepRequest from a dict
tenant_cmf_step_request_from_dict = TenantCmfStepRequest.from_dict(tenant_cmf_step_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


