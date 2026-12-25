# TenantValidateRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**yaml** | **str** |  | [optional] 
**session_id** | **str** |  | [optional] 
**include_snapshot** | **bool** |  | [optional] 

## Example

```python
from webrobot.models.tenant_validate_request import TenantValidateRequest

# TODO update the JSON string below
json = "{}"
# create an instance of TenantValidateRequest from a JSON string
tenant_validate_request_instance = TenantValidateRequest.from_json(json)
# print the JSON string representation of the object
print(TenantValidateRequest.to_json())

# convert the object into a dict
tenant_validate_request_dict = tenant_validate_request_instance.to_dict()
# create an instance of TenantValidateRequest from a dict
tenant_validate_request_from_dict = TenantValidateRequest.from_dict(tenant_validate_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


